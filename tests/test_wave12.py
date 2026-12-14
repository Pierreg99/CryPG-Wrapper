import json
import pathlib
import subprocess
import sys
import unittest
from adapters.hardware import capabilities
class Wave12(unittest.TestCase):
    def test_hardware_contract(self):
        c=capabilities()
        self.assertIn(c["pointer_bits"],(32,64))
        self.assertIn(c["byte_order"],("little","big"))
        self.assertEqual(c["gpu"]["status"],"NOT_PROBED")
        self.assertEqual(c["native_plugin"]["status"],"NOT_PROBED")
        self.assertNotIn("hostname",c)
    def test_cargo_edge(self):
        bom=json.loads(subprocess.check_output([sys.executable,"scripts/sbom.py"]))
        edges={x["ref"]:x["dependsOn"] for x in bom["dependencies"]}
        self.assertIn("pkg:cargo/wrapper-core@0.1.0",edges["pkg:cargo/wrapper-cli@0.1.0"])
if __name__=="__main__":unittest.main()
