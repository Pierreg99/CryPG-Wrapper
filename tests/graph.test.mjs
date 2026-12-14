import assert from "node:assert/strict";
import {validateGraph} from "../studio/graph.mjs";
const n=[{id:"a",kind:"source"},{id:"b",kind:"output"}];
assert.deepEqual(validateGraph(n,[["a","b"]]),["a","b"]);
assert.throws(()=>validateGraph(n,[["a","b"],["b","a"]]),/Cycle/);
assert.throws(()=>validateGraph(n,[["a","x"]]),/Invalid edge/);
console.log("Graph contract passed");
