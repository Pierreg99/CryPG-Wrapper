import json
import pathlib
import subprocess
import tempfile
import unittest
from scripts.release_evidence import evidence
from scripts.verify_release_evidence import verify

class SignatureTest(unittest.TestCase):
    def test_detached_signature_and_tamper(self):
        with tempfile.TemporaryDirectory(dir=".") as d:
            root=pathlib.Path(d).resolve()
            data=root/"artifact";data.write_bytes(b"abc")
            # Evidence records paths relative to repository cwd, not the temp dir.
            doc=root/"evidence.json";doc.write_text(json.dumps(evidence([data],"a"*40,"1","1")))
            private=root/"test-key";public=root/"test-public";sig=root/"signature"
            subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out",str(private)],check=True)
            subprocess.run(["openssl","pkey","-in",str(private),"-pubout","-out",str(public)],check=True)
            subprocess.run(["openssl","pkeyutl","-sign","-inkey",str(private),"-rawin","-in",str(doc),"-out",str(sig)],check=True)
            self.assertEqual(verify(doc,sig,public,pathlib.Path.cwd(),"a"*40),1)
            with self.assertRaises(ValueError):verify(doc,sig,public,pathlib.Path.cwd(),"b"*40)
            data.write_bytes(b"abd")
            with self.assertRaises(ValueError):verify(doc,sig,public,pathlib.Path.cwd(),"a"*40)
            data.write_bytes(b"abc")
            wrong=root/"wrong-public";wrong_private=root/"wrong-key"
            subprocess.run(["openssl","genpkey","-algorithm","X25519","-out",str(wrong_private)],check=True)
            subprocess.run(["openssl","pkey","-in",str(wrong_private),"-pubout","-out",str(wrong)],check=True)
            with self.assertRaises(ValueError):verify(doc,sig,wrong,pathlib.Path.cwd(),"a"*40)
            original=doc.read_text()
            doc.write_text(original[:-1]+', "schema": 1}')
            subprocess.run(["openssl","pkeyutl","-sign","-inkey",str(private),"-rawin","-in",str(doc),"-out",str(sig)],check=True)
            with self.assertRaises(ValueError):verify(doc,sig,public,pathlib.Path.cwd(),"a"*40)
            doc.write_text(original)
            subprocess.run(["openssl","pkeyutl","-sign","-inkey",str(private),"-rawin","-in",str(doc),"-out",str(sig)],check=True)
            doc.write_text(doc.read_text()+" ")
            with self.assertRaises(ValueError):verify(doc,sig,public,pathlib.Path.cwd(),"a"*40)
if __name__=="__main__":unittest.main()
