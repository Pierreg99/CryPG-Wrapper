import unittest
from scripts.ios_simulator_smoke import select_runtime
class RuntimeSelection(unittest.TestCase):
    def test_select_compatible_installed_only(self):
        def runtime(n,available=True):
            return {"identifier":"com.apple.CoreSimulator.SimRuntime.iOS-"+str(n),"version":str(n)+".0","isAvailable":available}
        def device(kind,available=True):
            return {"name":"iPhone test","deviceTypeIdentifier":kind,"isAvailable":available}
        a,b,c,d=runtime(14),runtime(18),runtime(26),runtime(17,False)
        data={"runtimes":[c,a,d,b],"devices":{x["identifier"]:[device(x["version"])] for x in (a,b,c,d)}}
        self.assertEqual(select_runtime(data),((18,0),b["identifier"],"18.0"))
        data["devices"][b["identifier"]]=[device("unavailable",False)]
        self.assertEqual(select_runtime(data),((26,0),c["identifier"],"26.0"))
        self.assertIsNone(select_runtime({"runtimes":[a,d]}))
if __name__=="__main__":unittest.main()
