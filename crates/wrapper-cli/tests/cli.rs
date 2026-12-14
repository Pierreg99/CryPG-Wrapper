use std::process::Command;
#[test]
fn cli_contract() {
    let binary = env!("CARGO_BIN_EXE_crypg-wrap");
    let out = Command::new(binary).args(["add", "20", "22"]).output().unwrap();
    assert!(out.status.success());
    assert_eq!(String::from_utf8_lossy(&out.stdout).trim(), "42");
    let out = Command::new(binary).args(["generate", "swift"]).output().unwrap();
    assert!(!out.status.success());
    let out = Command::new(binary).args(["targets"]).output().unwrap();
    assert_eq!(String::from_utf8_lossy(&out.stdout).lines().count(), 18);
}
