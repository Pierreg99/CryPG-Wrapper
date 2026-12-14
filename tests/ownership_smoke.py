import hashlib
import pathlib
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"bindings/python"))
from ownership import OwnedWrapper
path=pathlib.Path(sys.argv.pop(1)).resolve(strict=True)
with path.open("rb") as stream:digest=hashlib.file_digest(stream,"sha256").hexdigest()
class Ownership(unittest.TestCase):
    def test_digest_and_lifetime(self):
        with self.assertRaises(ValueError):OwnedWrapper(path,"0"*64)
        with OwnedWrapper(path,digest) as w:
            with ThreadPoolExecutor(max_workers=2) as pool:
                self.assertEqual(list(pool.map(lambda n:w.add(n,2),range(16))),list(range(2,18)))
            with self.assertRaises(OverflowError):w.add(2147483647,1)
        w.close()
        with self.assertRaises(RuntimeError):w.add(20,22)
        with self.assertRaises(RuntimeError):w.__enter__()
if __name__=="__main__":unittest.main()
