import pathlib
import tempfile
import unittest
from unittest.mock import patch
from adapters.database import VectorStore
from adapters.hardware import capabilities
class Wave10(unittest.TestCase):
    def test_capacity_update_and_delete(self):
        with tempfile.TemporaryDirectory() as d:
            with VectorStore(pathlib.Path(d)/"store.sqlite",2) as store:
                for i in range(1024):store.put(str(i),[1,0])
                with self.assertRaises(ValueError):store.put("overflow",[0,1])
                store.put("0",[0,1])
                self.assertEqual(store.search([0,1],1)[0][0],"0")
                self.assertTrue(store.delete("0"))
                self.assertFalse(store.delete("0"))
                store.put("replacement",[0,1])
                self.assertEqual(store.search([0,1],1)[0][0],"replacement")
    def test_hardware_unknown(self):
        with patch("adapters.hardware.os.cpu_count",return_value=None):
            c=capabilities()
        self.assertIsNone(c["logical_cpus"])
        self.assertEqual(c["gpu"]["status"],"NOT_PROBED")
        self.assertNotIn("hostname",c)
if __name__=="__main__":unittest.main()
