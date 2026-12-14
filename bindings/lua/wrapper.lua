local ffi=require("ffi")
ffi.cdef[[uint32_t crypg_abi_version(void); int64_t crypg_add_packed(int32_t,int32_t);]]
return function(path)
  assert(path:sub(1,1)=="/","trusted absolute Unix path required")
  local lib=ffi.load(path)
  assert(lib.crypg_abi_version()==1,"ABI mismatch")
  return function(a,b)
    local function valid(v) return type(v)=="number" and v%1==0 and v>=-2147483648 and v<=2147483647 end
    assert(valid(a) and valid(b),"int32 required")
    local r=tonumber(lib.crypg_add_packed(a,b))
    assert(r<4294967296,"overflow")
    return r>=2147483648 and r-4294967296 or r
  end
end
