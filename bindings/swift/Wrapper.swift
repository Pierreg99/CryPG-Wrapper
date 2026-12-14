import CryPGNative
public enum WrapperError: Error { case abiMismatch, overflow }
public func add(_ a: Int32, _ b: Int32) throws -> Int32 {
    guard crypg_abi_version() == 1 else { throw WrapperError.abiMismatch }
    let r = crypg_add_packed(a,b)
    guard r >> 32 == 0 else { throw WrapperError.overflow }
    return Int32(truncatingIfNeeded: r)
}
