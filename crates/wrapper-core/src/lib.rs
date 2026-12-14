#![deny(unsafe_op_in_unsafe_fn)]
use std::collections::BTreeMap;

pub const ABI_VERSION: u32 = 1;
pub const TARGETS: [&str; 18] = [
    "rust", "c", "cpp", "csharp", "python", "java", "kotlin", "javascript",
    "typescript", "swift", "go", "ruby", "lua", "dart", "php", "zig",
    "assembly", "crypg",
];

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Error {
    InvalidName, Duplicate, Missing, Unsupported, Overflow, Denied, Budget,
}
impl std::fmt::Display for Error {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{self:?}")
    }
}
impl std::error::Error for Error {}

pub fn valid_name(name: &str) -> bool {
    let mut chars = name.bytes();
    name.len() <= 64
        && matches!(chars.next(), Some(b'a'..=b'z' | b'A'..=b'Z' | b'_'))
        && chars.all(|c| c.is_ascii_alphanumeric() || c == b'_')
}

pub fn checked_add(a: i32, b: i32) -> Result<i32, Error> {
    a.checked_add(b).ok_or(Error::Overflow)
}

#[repr(C)]
#[derive(Debug, PartialEq, Eq)]
pub struct AddResult {
    pub status: i32,
    pub value: i32,
}

#[no_mangle]
pub extern "C" fn crypg_abi_version() -> u32 {
    ABI_VERSION
}

#[no_mangle]
pub extern "C" fn crypg_add(a: i32, b: i32) -> AddResult {
    match checked_add(a, b) {
        Ok(value) => AddResult { status: 0, value },
        Err(_) => AddResult { status: 1, value: 0 },
    }
}

/// Scalar ABI extension; high word status, low word signed i32 bits.
#[no_mangle]
pub extern "C" fn crypg_add_packed(a: i32, b: i32) -> i64 {
    let r = crypg_add(a, b);
    (i64::from(r.status) << 32) | i64::from(r.value as u32)
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Capability {
    Local, Network, Paid, NativeLoad,
}

#[derive(Debug, Default)]
pub struct Policy {
    pub network: bool,
    pub paid: bool,
    pub native_load: bool,
    pub remaining_units: u64,
}
impl Policy {
    pub fn authorize(&mut self, cap: Capability, units: u64) -> Result<(), Error> {
        let allowed = match cap {
            Capability::Local => true,
            Capability::Network => self.network,
            Capability::Paid => self.network && self.paid,
            Capability::NativeLoad => self.native_load,
        };
        if !allowed {
            return Err(Error::Denied);
        }
        self.remaining_units = self.remaining_units.checked_sub(units).ok_or(Error::Budget)?;
        Ok(())
    }
}

#[derive(Debug, Default)]
pub struct Registry {
    entries: BTreeMap<String, Capability>,
}
impl Registry {
    pub fn register(&mut self, name: &str, cap: Capability) -> Result<(), Error> {
        if !valid_name(name) { return Err(Error::InvalidName); }
        if self.entries.contains_key(name) { return Err(Error::Duplicate); }
        self.entries.insert(name.to_owned(), cap);
        Ok(())
    }
    pub fn authorize(&self, name: &str, policy: &mut Policy, units: u64) -> Result<(), Error> {
        policy.authorize(*self.entries.get(name).ok_or(Error::Missing)?, units)
    }
    pub fn names(&self) -> impl Iterator<Item = &str> {
        self.entries.keys().map(String::as_str)
    }
}

pub trait Adapter {
    fn capability(&self) -> Capability;
    fn invoke(&self, input: &str) -> Result<String, Error>;
}
pub fn dispatch(adapter: &dyn Adapter, policy: &mut Policy, input: &str) -> Result<String, Error> {
    if input.len() > 4096 { return Err(Error::Denied); }
    policy.authorize(adapter.capability(), 1)?;
    adapter.invoke(input)
}
pub struct Echo;
impl Adapter for Echo {
    fn capability(&self) -> Capability { Capability::Local }
    fn invoke(&self, input: &str) -> Result<String, Error> { Ok(input.to_owned()) }
}

pub const C_HEADER: &str = include_str!("../../../include/crypg_wrapper.h");
pub const PYTHON_BINDING: &str = include_str!("../../../bindings/python/crypg.py");
pub const CPP_BINDING: &str = include_str!("../../../bindings/cpp/crypg.hpp");
pub fn generate(target: &str) -> Result<&'static str, Error> {
    match target {
        "c" => Ok(C_HEADER),
        "cpp" => Ok(CPP_BINDING),
        "python" => Ok(PYTHON_BINDING),
        "rust" => Ok(include_str!("../../../crates/wrapper-core/examples/sdk.rs")),
        "csharp" => Ok(include_str!("../../../bindings/csharp/Wrapper.cs")),
        "java" => Ok(include_str!("../../../bindings/java/crypg/Wrapper.java")),
        "kotlin" => Ok(include_str!("../../../bindings/kotlin/Wrapper.kt")),
        "swift" => Ok(include_str!("../../../bindings/swift/Wrapper.swift")),
        "go" => Ok(include_str!("../../../bindings/go/wrapper.go")),
        "ruby" => Ok(include_str!("../../../bindings/ruby/wrapper.rb")),
        "lua" => Ok(include_str!("../../../bindings/lua/wrapper.lua")),
        "dart" => Ok(include_str!("../../../bindings/dart/wrapper.dart")),
        "php" => Ok(include_str!("../../../bindings/php/wrapper.php")),
        "zig" => Ok(include_str!("../../../bindings/zig/wrapper.zig")),
        "assembly" => Ok(include_str!("../../../bindings/assembly/wrapper.S")),
        "javascript" => Ok(include_str!("../../../bindings/javascript/wrapper.mjs")),
        "typescript" => Ok(include_str!("../../../bindings/typescript/wrapper.d.mts")),
        _ => Err(Error::Unsupported),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn arithmetic_and_abi() {
        assert_eq!(crypg_abi_version(), 1);
        assert_eq!(crypg_add(20, 22), AddResult { status: 0, value: 42 });
        assert_eq!(crypg_add(i32::MAX, 1).status, 1);
        assert_eq!(checked_add(i32::MIN, -1), Err(Error::Overflow));
    }
    #[test]
    fn packed_abi() {
        assert_eq!(crypg_add_packed(-42,2) as i32,-40);
        assert_eq!(crypg_add_packed(i32::MAX,1),1_i64<<32);
        assert_eq!(crypg_add_packed(i32::MIN,-1),1_i64<<32);
    }
    #[test]
    fn policy_default_deny() {
        let mut p = Policy::default();
        for cap in [Capability::Network, Capability::Paid, Capability::NativeLoad] {
            assert_eq!(p.authorize(cap, 0), Err(Error::Denied));
        }
        assert_eq!(p.authorize(Capability::Local, 1), Err(Error::Budget));
    }
    #[test]
    fn budget_is_atomic() {
        let mut p = Policy { remaining_units: 2, ..Policy::default() };
        assert_eq!(p.authorize(Capability::Local, 3), Err(Error::Budget));
        assert_eq!(p.remaining_units, 2);
        assert_eq!(dispatch(&Echo, &mut p, "hello").unwrap(), "hello");
        assert_eq!(p.remaining_units, 1);
        assert_eq!(dispatch(&Echo, &mut p, &"x".repeat(4097)), Err(Error::Denied));
        assert_eq!(p.remaining_units, 1);
    }
    #[test]
    fn registry_does_not_overwrite() {
        let mut r = Registry::default();
        assert_eq!(r.register("../evil", Capability::Local), Err(Error::InvalidName));
        r.register("api", Capability::Network).unwrap();
        assert_eq!(r.register("api", Capability::Local), Err(Error::Duplicate));
        assert_eq!(r.authorize("api", &mut Policy::default(), 0), Err(Error::Denied));
        assert_eq!(r.authorize("unknown", &mut Policy::default(), 0), Err(Error::Missing));
    }
    #[test]
    fn generation_is_explicit() {
        assert_eq!(TARGETS.len(), 18);
        for t in TARGETS.into_iter().filter(|t| *t != "crypg") { assert!(!generate(t).unwrap().is_empty()); }
        for t in ["crypg", "../etc", "unknown"] { assert_eq!(generate(t), Err(Error::Unsupported)); }
    }
}
