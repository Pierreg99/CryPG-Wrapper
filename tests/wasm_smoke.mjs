import {readFile} from "node:fs/promises";
import assert from "node:assert/strict";
import {loadWrapper} from "../bindings/javascript/wrapper.mjs";
const w=await loadWrapper(await readFile("target/wasm32-unknown-unknown/debug/wrapper_core.wasm"));
assert.equal(w.add(-42,2),-40);
assert.equal(w.add(20,22),42);
assert.throws(()=>w.add(2147483647,1),RangeError);
assert.throws(()=>w.add(2**32,1),RangeError);
console.log("WASM Node ABI smoke passed");
