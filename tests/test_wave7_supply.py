import unittest
from scripts.hash_lock_from_report import lock_lines
class Lock(unittest.TestCase):
    def item(self,version="1.0",digest="a"*64):
        return {"metadata":{"name":"Sample_Pkg","version":version},"download_info":{"archive_info":{"hashes":{"sha256":digest}}},"is_direct":False}
    def test_exact(self):
        self.assertEqual(lock_lines({"install":[self.item()]},"sample-pkg==1.0\n"),["sample-pkg==1.0 --hash=sha256:"+"a"*64])
    def test_reject(self):
        for report in [{"install":[self.item("2.0")]},{"install":[self.item(digest="bad")]},{"install":[]},{"install":[self.item(),self.item()]}]:
            with self.assertRaises(ValueError):lock_lines(report,"sample-pkg==1.0")
        item=self.item();item["is_direct"]=True
        with self.assertRaises(ValueError):lock_lines({"install":[item]},"sample-pkg==1.0")
if __name__=="__main__":unittest.main()
