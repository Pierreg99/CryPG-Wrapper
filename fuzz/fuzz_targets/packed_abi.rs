#![no_main]
use libfuzzer_sys::fuzz_target;
fuzz_target!(|data: &[u8]| {
    if data.len() < 8 { return; }
    let a = i32::from_le_bytes(data[..4].try_into().unwrap());
    let b = i32::from_le_bytes(data[4..8].try_into().unwrap());
    let r = wrapper_core::crypg_add_packed(a,b);
    match a.checked_add(b) {
        Some(expected) => {
            assert_eq!(r >> 32,0);
            assert_eq!(r as i32,expected);
        }
        None => assert_eq!(r,1_i64 << 32),
    }
});
