import unittest
from adapters.local import rest, manifest, provider_fixture, PROVIDERS, sqlite_lookup, McpSession
class LocalContracts(unittest.TestCase):
    def test_rest(self):
        self.assertEqual(rest("POST","/v1/add",b'{"a":20,"b":22}'),(200,{"value":42}))
        for raw in [b'{"a":true,"b":2}',b'{"a":"1","b":2}',b'{"a":2147483647,"b":1}',b'{"a":1,"a":2,"b":3}',b'{}',b'x'*8193]:
            self.assertEqual(rest("POST","/v1/add",raw)[0],400)
        self.assertEqual(rest("GET","/v1/add")[0],404)
    def test_provider(self):
        for p in PROVIDERS:
            self.assertEqual(provider_fixture(p,"hello")["external_calls"],0)
            with self.assertRaises(PermissionError): provider_fixture(p,"hello",live=True)
    def test_manifest(self):
        self.assertEqual(manifest({"name":"local_add","version":1,"capability":"local"})["name"],"local_add")
        for value in [{"name":"../evil","version":1,"capability":"local"},{"name":"ok","version":1,"capability":"network"}]:
            with self.assertRaises(ValueError): manifest(value)
    def test_db(self):
        self.assertEqual(sqlite_lookup("local_add"),1)
        self.assertIsNone(sqlite_lookup("' OR 1=1 --"))
    def test_mcp(self):
        s=McpSession()
        def call(method,params=None): return s.handle({"jsonrpc":"2.0","id":1,"method":method,"params":params or {}})
        self.assertIn("error",call("tools/list"))
        self.assertIn("result",call("initialize",{"protocolVersion":"2025-03-26"}))
        self.assertIsNone(s.handle({"jsonrpc":"2.0","method":"notifications/initialized"}))
        self.assertEqual(call("tools/list")["result"]["tools"][0]["name"],"add")
        self.assertEqual(call("tools/call",{"name":"add","arguments":{"a":20,"b":22}})["result"]["content"][0]["text"],"42")
        self.assertIn("error",call("tools/call",{"name":"shell"}))
        self.assertTrue(call("tools/call",{"name":"add","arguments":{}})["result"]["isError"])
        self.assertTrue(call("tools/call",{"name":"add","arguments":{"a":"bad","b":2}})["result"]["isError"])
if __name__=="__main__": unittest.main()
