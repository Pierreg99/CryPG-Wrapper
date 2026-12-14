"""Authenticated loopback REST service; not an internet-facing deployment."""
import hmac
import json
import os
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from .local import rest, MAX_BYTES

def make_handler(token):
    if not isinstance(token,str) or not re.fullmatch(r"[A-Za-z0-9_-]{32,128}",token):
        raise ValueError("use a random URL-safe token of at least 32 characters")
    expected=("Bearer "+token).encode("ascii")
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def setup(self):
            super().setup()
            self.connection.settimeout(3)
        def reply(self,status,data):
            body=json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(body)))
            self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff")
            self.end_headers()
            self.wfile.write(body)
        def do_POST(self):
            supplied=self.headers.get_all("Authorization",[])
            if len(supplied)!=1 or not hmac.compare_digest(supplied[0].encode("latin1"),expected):
                return self.reply(401,{"error":"unauthorized"})
            if self.headers.get("Transfer-Encoding") or len(self.headers.get_all("Content-Length",[]))!=1:
                return self.reply(400,{"error":"invalid framing"})
            length=self.headers.get("Content-Length","")
            if not re.fullmatch(r"[0-9]{1,5}",length):
                return self.reply(400,{"error":"invalid length"})
            n=int(length)
            if n>MAX_BYTES: return self.reply(413,{"error":"too large"})
            if self.headers.get_content_type()!="application/json":
                return self.reply(415,{"error":"JSON required"})
            try: raw=self.rfile.read(n)
            except TimeoutError: return self.reply(408,{"error":"timeout"})
            if len(raw)!=n: return self.reply(400,{"error":"truncated body"})
            status,body=rest("POST",self.path,raw)
            self.reply(status,body)
    return Handler

def main():
    token=os.environ.get("CRYPG_LOCAL_TOKEN","")
    with HTTPServer(("127.0.0.1",8765),make_handler(token)) as server:
        server.serve_forever()
if __name__=="__main__": main()
