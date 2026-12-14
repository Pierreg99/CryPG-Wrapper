import assert from "node:assert/strict";
import {decodeProject,encodeProject} from "../studio/project.mjs";
const nodes=[{id:"n1",kind:"source"},{id:"n2",kind:"output"}],edges=[["n1","n2"]];
assert.deepEqual(decodeProject(encodeProject(nodes,edges)),{version:1,nodes,edges});
assert.throws(()=>decodeProject(JSON.stringify({version:1,nodes,edges:[...edges,["n2","n1"]]})),/Cycle/);
assert.throws(()=>decodeProject('{"version":1,"nodes":[null],"edges":[]}'),/Invalid node/);
assert.throws(()=>decodeProject("x".repeat(16385)),/Project limit/);
console.log("Studio project import/export contract passed");
