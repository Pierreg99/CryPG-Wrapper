import base64
import json
import pathlib
import random
import subprocess
import tempfile
import time
import unittest
from adapters.local import add,parse
from adapters.provider_gate import Request,Approval,Ledger,invoke
from adapters.mcp_modern import handle,VERSION,VERSION_KEY
from adapters.plugin_verify import payload,verify
from adapters.isolated_add import isolated_add
from adapters.protocol_contracts import graphql_add,grpc_add,websocket_message

class Wave4(unittest.TestCase):
    def test_providers(self):
        for p in ("openai","anthropic","gemini","grok","ollama"):
            q=Request(p,"test-model","hello",32)
            approved=Approval(q.fingerprint(),10,time.time()+60)
            ledger=Ledger(10)
            def fake(body,key):return json.loads(body)
            with self.assertRaises(PermissionError):invoke(q,approved,ledger,key="fake",transport=fake)
            with self.assertRaises(PermissionError):invoke(q,None,ledger,key="fake",live=True,transport=fake)
            self.assertIsInstance(invoke(q,approved,ledger,key="fake",live=True,transport=fake),dict)
            self.assertEqual(ledger.remaining,0)
        self.assertNotEqual(Request("grok","test-model","hello",32).fingerprint(),Request("anthropic","test-model","hello",32).fingerprint())
    def test_mcp(self):
        def call(method,params=None,version=VERSION):
            return handle({"jsonrpc":"2.0","id":1,"method":method,"params":{"_meta":{VERSION_KEY:version},**(params or {})}})
        self.assertEqual(call("server/discover")["result"]["supportedVersions"],[VERSION])
        for method in ("server/discover","tools/list"):
            self.assertEqual(call(method)["result"]["cacheScope"],"private")
            self.assertEqual(call(method)["result"]["ttlMs"],0)
        self.assertEqual(call("tools/list",version="old")["error"]["code"],-32022)
        self.assertEqual(call("tools/call",{"name":"add","arguments":{"a":20,"b":22}})["result"]["content"][0]["text"],"42")
        self.assertIn("error",call("tools/call",{"name":"shell"}))
        self.assertEqual(call("ping")["result"]["_meta"]["io.modelcontextprotocol/serverInfo"]["name"],"crypg-wrapper")
    def test_signature(self):
        m={"name":"local_add","version":1,"capability":"local"}
        with tempfile.TemporaryDirectory() as d:
            r=pathlib.Path(d)
            subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out",str(r/"private")],check=True,capture_output=True)
            key=subprocess.check_output(["openssl","pkey","-in",str(r/"private"),"-pubout"])
            (r/"data").write_bytes(payload(m,b"artifact"))
            sig=subprocess.check_output(["openssl","pkeyutl","-sign","-inkey",str(r/"private"),"-rawin","-in",str(r/"data")])
            tag=base64.b64encode(sig).decode()
            self.assertTrue(verify(m,b"artifact",tag,key))
            self.assertFalse(verify(m,b"altered",tag,key))
            self.assertFalse(verify(dict(m,name="other"),b"artifact",tag,key))
    def test_isolation(self):
        binary=pathlib.Path("target/debug/crypg-wrap").resolve()
        self.assertEqual(isolated_add(binary,20,22),42)
        with self.assertRaises(ValueError):isolated_add(binary,2147483647,1)
    def test_contracts(self):
        self.assertEqual(graphql_add(20,22),{"data":{"add":42}})
        self.assertEqual(grpc_add(20,22),{"value":42})
        self.assertEqual(websocket_message({"id":"x","a":20,"b":22}),{"id":"x","value":42})
        with self.assertRaises(ValueError):websocket_message({"id":"x","a":True,"b":22})
    def test_seeded_fuzz(self):
        rng=random.Random(42)
        for _ in range(2000):
            a,b=(rng.randint(-2**31,2**31-1) for _ in range(2))
            if -2**31<=a+b<2**31:self.assertEqual(add({"a":a,"b":b}),a+b)
            else:
                with self.assertRaises(ValueError):add({"a":a,"b":b})
        for raw in (b'{"x":1,"x":2}',b"NaN",b"x"*8193):
            with self.assertRaises(ValueError):parse(raw)
if __name__=="__main__":unittest.main()
