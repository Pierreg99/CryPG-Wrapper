"""Host ctypes check of both ABI exports, using the explicitly built library."""
import ctypes
import pathlib
import sys
class Result(ctypes.Structure):
    _fields_=[("status",ctypes.c_int32),("value",ctypes.c_int32)]
lib=ctypes.CDLL(str(pathlib.Path(sys.argv[1]).resolve(strict=True)))
lib.crypg_abi_version.restype=ctypes.c_uint32
lib.crypg_add.argtypes=[ctypes.c_int32,ctypes.c_int32]
lib.crypg_add.restype=Result
lib.crypg_add_packed.argtypes=[ctypes.c_int32,ctypes.c_int32]
lib.crypg_add_packed.restype=ctypes.c_int64
assert lib.crypg_abi_version()==1
for a,b in [(20,22),(-42,2),(2147483647,1),(-2147483648,-1),(0,0)]:
    result=lib.crypg_add(a,b)
    packed=lib.crypg_add_packed(a,b)
    expected=a+b
    if -2**31<=expected<2**31:
        assert result.status==0 and result.value==expected
        assert packed>>32==0 and ctypes.c_int32(packed).value==expected
    else:
        assert result.status==1 and packed==1<<32
print("Host ABI matrix smoke passed")
