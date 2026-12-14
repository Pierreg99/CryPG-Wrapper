fn main() -> Result<(), wrapper_core::Error> {
    assert_eq!(wrapper_core::checked_add(20,22)?,42);
    Ok(())
}
