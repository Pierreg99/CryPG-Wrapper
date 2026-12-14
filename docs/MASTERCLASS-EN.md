# Masterclass EN – foundation
1. Install Rust; run `cargo test --workspace --locked`.
2. Run `cargo run -p wrapper-cli -- add 20 22` for checked i32 arithmetic.
3. Run `cargo build --workspace --locked` to build the library and CLI.
4. Run `cargo run -p wrapper-cli -- generate c` for the C header; C++ also needs it.
5. Python: load only a trusted absolute library path; Linux smoke: `python3 tests/python_smoke.py`.
6. Run `cargo run -p wrapper-cli -- benchmark` for a local timing measurement.
7. Registry and policy deny network/paid access by default; units are not monetary costs.
Further lessons are planned in the roadmap.
