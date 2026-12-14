import assert from "node:assert/strict";
import {probeGraphics} from "../studio/gpu.mjs";
assert.deepEqual(probeGraphics(()=>({getContext:()=>null})),{backend:"CPU_REFERENCE",status:"FALLBACK",hardware:"UNKNOWN",pixel:[255,0,0,255]});
assert.equal(probeGraphics(()=>{throw Error("unavailable")}).backend,"CPU_REFERENCE");
console.log("Graphics explicit CPU reference fallback contract passed");
