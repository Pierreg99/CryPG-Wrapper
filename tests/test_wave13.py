import pathlib
import tempfile
import unittest
from scripts.release_evidence import evidence
class ReleaseEvidence(unittest.TestCase):
    def test_hash_and_no_approval(self):
        with tempfile.TemporaryDirectory(dir=".") as d:
            p=pathlib.Path(d)/"a";p.write_bytes(b"abc")
            e=evidence([p],"a"*40,"1","2")
            self.assertEqual(e["artifacts"][0]["sha256"],"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
            self.assertFalse(e["release_approved"])
            with self.assertRaises(ValueError):evidence([p,p],"a"*40,"1","2")
            with self.assertRaises(ValueError):evidence([p],"not-sha","1","2")
if __name__=="__main__":unittest.main()
