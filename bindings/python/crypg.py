"""Explicit-path ctypes binding for the CryPG ABI v1."""
import ctypes
from pathlib import Path

class AddResult(ctypes.Structure):
    _fields_ = [("status", ctypes.c_int32), ("value", ctypes.c_int32)]

class Wrapper:
    def __init__(self, path):
        # Caller must trust the library; this is not a loader sandbox.
        path = Path(path)
        if not path.is_absolute():
            raise ValueError("absolute trusted library path required")
        self.lib = ctypes.CDLL(str(path))
        self.lib.crypg_abi_version.restype = ctypes.c_uint32
        self.lib.crypg_abi_version.argtypes = []
        if self.lib.crypg_abi_version() != 1:
            raise RuntimeError("ABI mismatch")
        self.lib.crypg_add.argtypes = [ctypes.c_int32, ctypes.c_int32]
        self.lib.crypg_add.restype = AddResult

    def add(self, a, b):
        for v in (a, b):
            if type(v) is not int or not -(2**31) <= v < 2**31:
                raise ValueError("signed int32 required")
        r = self.lib.crypg_add(a, b)
        if r.status:
            raise OverflowError("CryPG add overflow")
        return r.value
