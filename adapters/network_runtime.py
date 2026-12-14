"""Authenticated loopback transports for the add contract.
Development service, not public TLS deployment. No provider routes.
"""
import hmac
import json
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import grpc
from graphql import build_schema, graphql_sync
from websockets.sync.server import serve
from .local import add, parse, MAX_BYTES
from .protocol_contracts import websocket_message
from .mcp_modern import handle

def token_check(token):
    if not isinstance(token,str) or len(token)<32 or len(token)>128 or not token.isascii() or not all(c.isalnum() or c in "_-" for c in token):
        raise ValueError("random URL-safe token required")
    return "Bearer "+token

def authorized(value,expected):
    return isinstance(value,str) and hmac.compare_digest(value.encode("utf-8"),expected.encode("ascii"))

def http_server(token):
    expected=token_check(token)
    schema=build_schema((Path(__file__).resolve().parents[1]/"schemas/wrapper.graphql").read_text())
    def resolve(_,info,a,b):
        return add({"a":a,"b":b})
    schema.get_type("Query").fields["add"].resolve=resolve
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def setup(self):
            super().setup()
            self.connection.settimeout(3)
        def reply(self,status,value):
            raw=json.dumps(value,separators=(",",":")).encode()
            self.send_response(status)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(raw)))
            self.send_header("Cache-Control","no-store")
            self.end_headers()
            self.wfile.write(raw)
        def do_POST(self):
            auth=self.headers.get_all("Authorization",[])
            if len(auth)!=1 or not authorized(auth[0],expected):return self.reply(401,{"error":"unauthorized"})
            if self.path not in ("/graphql","/mcp"):return self.reply(404,{"error":"not found"})
            lengths=self.headers.get_all("Content-Length",[])
            if len(lengths)!=1 or not lengths[0].isascii() or not lengths[0].isdigit() or len(lengths[0])>5 or self.headers.get("Transfer-Encoding"):
                return self.reply(400,{"error":"invalid framing"})
            n=int(lengths[0])
            if n>MAX_BYTES:return self.reply(413,{"error":"too large"})
            if self.headers.get_content_type()!="application/json":return self.reply(415,{"error":"JSON required"})
            try:
                raw=self.rfile.read(n)
                if len(raw)!=n:raise ValueError("truncated")
                data=parse(raw)
                if self.path=="/mcp":
                    result=handle(data)
                    if result is None:
                        self.send_response(202);self.send_header("Content-Length","0");self.end_headers();return
                    return self.reply(200,result)
                if not isinstance(data,dict) or not isinstance(data.get("query"),str) or len(data["query"])>1024:raise ValueError("query")
                variables=data.get("variables")
                if variables is not None and not isinstance(variables,dict):raise ValueError("variables")
                result=graphql_sync(schema,data["query"],variable_values=variables)
                return self.reply(200,result.formatted)
            except (ValueError,TypeError,UnicodeError,RecursionError):return self.reply(400,{"error":"invalid input"})
            except TimeoutError:return self.reply(408,{"error":"timeout"})
    return HTTPServer(("127.0.0.1",0),Handler)

def grpc_server(token,pb,pb_grpc):
    expected=token_check(token)
    class Service(pb_grpc.WrapperServicer):
        def Add(self,request,context):
            auth=[v for k,v in context.invocation_metadata() if k=="authorization"]
            if len(auth)!=1 or not authorized(auth[0],expected):context.abort(grpc.StatusCode.UNAUTHENTICATED,"unauthorized")
            try:return pb.AddResponse(value=add({"a":request.a,"b":request.b}))
            except ValueError:context.abort(grpc.StatusCode.INVALID_ARGUMENT,"invalid input")
    server=grpc.server(ThreadPoolExecutor(max_workers=2),options=[("grpc.max_receive_message_length",8192),("grpc.max_send_message_length",8192)],maximum_concurrent_rpcs=4)
    pb_grpc.add_WrapperServicer_to_server(Service(),server)
    port=server.add_insecure_port("127.0.0.1:0")
    if not port:raise RuntimeError("bind failed")
    return server,port

def websocket_server(token):
    expected=token_check(token)
    def handler(conn):
        auth=conn.request.headers.get_all("Authorization")
        if len(auth)!=1 or not authorized(auth[0],expected):
            conn.close(1008,"unauthorized");return
        for _ in range(16):
            try:
                raw=conn.recv(timeout=3)
                if not isinstance(raw,str):raise ValueError("text only")
                result=websocket_message(parse(raw.encode("utf-8")))
                conn.send(json.dumps(result))
            except (ValueError,TypeError,UnicodeError,RecursionError):
                conn.close(1008,"invalid message");return
            except TimeoutError:
                conn.close(1008,"timeout");return
            except Exception:
                return
        conn.close(1000,"message limit")
    return serve(handler,"127.0.0.1",0,max_size=8192,open_timeout=3,close_timeout=2,origins=[None])
