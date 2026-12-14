extern "c" fn crypg_abi_version() u32;
extern "c" fn crypg_add_packed(a: i32, b: i32) i64;
pub fn add(a: i32, b: i32) !i32 {
    if (crypg_abi_version() != 1) return error.AbiMismatch;
    const r = crypg_add_packed(a,b);
    if (r >> 32 != 0) return error.Overflow;
    return @truncate(r);
}
