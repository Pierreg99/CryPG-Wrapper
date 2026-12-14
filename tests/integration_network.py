import http.client
import json
import pathlib
import subprocess
import sys
import tempfile
import threading
import unittest
import grpc
from websockets.sync.client import connect
from websockets.exceptions import ConnectionClosedError
from adapters.network_runtime import http_server,grpc_server,websocket_server
from adapters.mcp_modern import VERSION,VERSION_KEY

TOKEN="x"*32
AUTH="Bearer "+TOKEN
class Network(unittest.TestCase):
    def test_http_graphql_mcp(self):
        with http_server(TOKEN) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            def call(path,payload,auth=True):
                c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=4)
                headers={"Content-Type":"application/json"}
                if auth:headers["Authorization"]=AUTH
                try:
                    c.request("POST",path,json.dumps(payload),headers)
                    r=c.getresponse();return r.status,json.loads(r.read())
                finally:c.close()
            try:
                self.assertEqual(call("/graphql",{"query":"{add(a:20,b:22)}"},False)[0],401)
                self.assertEqual(call("/graphql",{"query":"query($a:Int!){add(a:$a,b:22)}","variables":{"a":20}}),(200,{"data":{"add":42}}))
                self.assertIn("errors",call("/graphql",{"query":"{add(a:2147483647,b:1)}"})[1])
                req={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"_meta":{VERSION_KEY:VERSION},"name":"add","arguments":{"a":20,"b":22}}}
                self.assertEqual(call("/mcp",req,False)[0],401)
                self.assertEqual(call("/mcp",req)[1]["result"]["content"][0]["text"],"42")
            finally:server.shutdown();thread.join(4)
    def test_grpc(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([sys.executable,"-m","grpc_tools.protoc","-Ischemas","--python_out="+d,"--grpc_python_out="+d,"schemas/wrapper.proto"],check=True)
            sys.path.insert(0,d)
            try:
                import wrapper_pb2 as pb
                import wrapper_pb2_grpc as svc
                server,port=grpc_server(TOKEN,pb,svc);server.start()
                try:
                    with grpc.insecure_channel("127.0.0.1:"+str(port)) as channel:
                        stub=svc.WrapperStub(channel);req=pb.AddRequest(a=20,b=22)
                        with self.assertRaises(grpc.RpcError) as err:stub.Add(req,timeout=3)
                        self.assertEqual(err.exception.code(),grpc.StatusCode.UNAUTHENTICATED)
                        self.assertEqual(stub.Add(req,metadata=(("authorization",AUTH),),timeout=3).value,42)
                        with self.assertRaises(grpc.RpcError) as err:stub.Add(pb.AddRequest(a=2147483647,b=1),metadata=(("authorization",AUTH),),timeout=3)
                        self.assertEqual(err.exception.code(),grpc.StatusCode.INVALID_ARGUMENT)
                finally:server.stop(0).wait(4)
            finally:sys.path.remove(d)
    def test_websocket(self):
        with websocket_server(TOKEN) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            url="ws://127.0.0.1:"+str(server.socket.getsockname()[1])
            try:
                with connect(url,open_timeout=3) as c:
                    with self.assertRaises(ConnectionClosedError):c.recv(timeout=3)
                with connect(url,additional_headers={"Authorization":AUTH},open_timeout=3) as c:
                    c.send('{"id":"a","a":20,"b":22}')
                    self.assertEqual(json.loads(c.recv(timeout=3)),{"id":"a","value":42})
                    c.send('{"id":"b","a":true,"b":1}')
                    with self.assertRaises(ConnectionClosedError):c.recv(timeout=3)
            finally:server.shutdown();thread.join(4)
if __name__=="__main__":unittest.main()
