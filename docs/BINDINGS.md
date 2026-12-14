# Binding matrix / Sprachbindungen
ABI v1 remains backward compatible. New scalar export returns int64: high word status (0 success, 1 overflow), low word signed int32 bits. No allocation, no pointers. Use trusted libraries only.
| Target | Source | Current gate |
|---|---|---|
| Rust | SDK example | host tests |
| C/C++/Python | header, C++ header, ctypes | Linux smoke |
| C# | P/Invoke | Wave 7 Linux runtime passed |
| Java | JNI + class | Linux JNI smoke |
| Kotlin | Java wrapper | Wave 7 host JVM passed; Android device NOT_RUN |
| Swift | C module map | compile/runtime NOT_RUN |
| Go | cgo | Linux smoke |
| Ruby | Fiddle | Linux smoke |
| Lua | LuaJIT FFI | runtime NOT_RUN |
| Dart | dart:ffi | runtime NOT_RUN |
| PHP | FFI (64-bit Unix) | Linux smoke |
| Zig | extern C | compile/runtime NOT_RUN |
| Assembly | ELF x86-64 trampoline | Linux smoke |
| JavaScript | WASM bytes | Node smoke |
| TypeScript | declaration for JS | typecheck NOT_RUN |
| CRYPG | no stable contract | BLOCKED |
Generator emits the primary source; accompanying headers, JNI shim, module map and JS implementation remain necessary. Desktop/mobile packaging and device tests are open; JNI is not evidence of Android readiness.
DE: Keine Freigabe für nicht getestete Bindings. Keine fremden nativen Bibliotheken laden.
