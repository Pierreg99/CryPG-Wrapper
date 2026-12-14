import http.client
import json
import threading
import time
import unittest
from http.server import HTTPServer
from adapters.http_server import make_handler
from adapters.provider_gate import Request, Approval, Ledger, invoke
from adapters.registry_auth import sign, verify

class Wave3(unittest.TestCase):
    def test_http(self):
        token="a"*32
        with HTTPServer(("127.0.0.1",0),make_handler(token)) as server:
            server.timeout=2
            def call(headers,body):
                thread=threading.Thread(target=server.handle_request)
                thread.start()
                c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
                try:
                    c.request("POST","/v1/add",body,headers)
                    r=c.getresponse()
                    return r.status,json.loads(r.read())
                finally: c.close();thread.join(4)
            self.assertEqual(call({"Content-Type":"application/json"},b'{"a":1,"b":2}')[0],401)
            h={"Authorization":"Bearer "+token,"Content-Type":"application/json"}
            self.assertEqual(call(h,b'{"a":20,"b":22}'),(200,{"value":42}))
            self.assertEqual(call(h,b'{"a":true,"b":22}')[0],400)
            self.assertEqual(call(h,b"x"*8193)[0],413)
    def test_gate(self):
        req=Request("openai","test-model","hello",32)
        approval=Approval(req.fingerprint(),10,time.time()+60)
        ledger=Ledger(10)
        calls=[]
        def fake(body,key):
            calls.append(json.loads(body))
            return {"offline":True}
        with self.assertRaises(PermissionError): invoke(req,approval,ledger,key="fake",transport=fake)
        with self.assertRaises(PermissionError): invoke(req,None,ledger,key="fake",live=True,transport=fake)
        with self.assertRaises(PermissionError): invoke(Request("openai","test-model","different",32),approval,ledger,key="fake",live=True,transport=fake)
        self.assertEqual(calls,[])
        self.assertEqual(invoke(req,approval,ledger,key="fake",live=True,transport=fake),{"offline":True})
        self.assertEqual(ledger.remaining,0)
        with self.assertRaises(PermissionError): invoke(req,approval,ledger,key="fake",live=True,transport=fake)
        self.assertEqual(len(calls),1)
        self.assertFalse(calls[0]["store"])
    def test_manifest(self):
        value={"name":"local_add","version":1,"capability":"local"}
        key=b"k"*32
        tag=sign(value,key)
        self.assertTrue(verify(value,tag,key))
        self.assertFalse(verify(dict(value,name="changed"),tag,key))
        self.assertFalse(verify(value,tag,b"x"*32))
        self.assertFalse(verify(value,"z"*64,key))
if __name__=="__main__": unittest.main()
