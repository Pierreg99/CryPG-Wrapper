import unittest
from adapters.native_sandbox import run_signed_add
class Wave6(unittest.TestCase):
    def test_bad_signature_denied(self):
        with self.assertRaises(PermissionError):
            run_signed_add({"name":"local_add","version":1,"capability":"local"},b"bad","bad",b"bad",20,22)
if __name__=="__main__":unittest.main()
