import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bindings/python"))
from crypg import Wrapper

class Smoke(unittest.TestCase):
    def test_abi(self):
        w = Wrapper(Path("target/debug/libwrapper_core.so").resolve())
        self.assertEqual(w.add(20, 22), 42)
        with self.assertRaises(OverflowError):
            w.add(2**31 - 1, 1)
        with self.assertRaises(ValueError):
            w.add(2**31, 0)
        with self.assertRaises(ValueError):
            Wrapper("relative.so")

if __name__ == "__main__":
    unittest.main()
