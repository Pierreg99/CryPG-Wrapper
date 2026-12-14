"""Explicit logical library ownership for trusted local libraries.
Digest verification is integrity, not trust or sandboxing. Caller must control
the file and directory against concurrent replacement. No explicit dlclose.
"""
import hashlib
import pathlib
import re
import threading
from crypg import Wrapper

class OwnedWrapper:
    def __init__(self,path,sha256):
        p=pathlib.Path(path)
        if not p.is_absolute() or not re.fullmatch(r"[a-f0-9]{64}",sha256):
            raise ValueError("absolute path and lowercase SHA-256 required")
        p=p.resolve(strict=True)
        if not p.is_file():raise ValueError("library file required")
        with p.open("rb") as stream:
            if hashlib.file_digest(stream,"sha256").hexdigest()!=sha256:
                raise ValueError("library digest mismatch")
        self._lock=threading.RLock()
        self._wrapper=Wrapper(p)
    def add(self,a,b):
        with self._lock:
            if self._wrapper is None:raise RuntimeError("library owner closed")
            return self._wrapper.add(a,b)
    def close(self):
        with self._lock:self._wrapper=None
    def __enter__(self):
        with self._lock:
            if self._wrapper is None:raise RuntimeError("library owner closed")
        return self
    def __exit__(self,*args):self.close()
