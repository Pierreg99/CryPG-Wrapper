import {validateGraph} from "./graph.mjs";
export function decodeProject(raw){
  if(typeof raw!=="string"||raw.length>16384)throw Error("Project limit");
  const p=JSON.parse(raw);
  if(!p||p.version!==1||!Array.isArray(p.nodes)||!Array.isArray(p.edges))throw Error("Invalid project");
  if(p.nodes.some(n=>!n||typeof n.id!=="string"||!/^n[1-9][0-9]{0,5}$/.test(n.id)))throw Error("Invalid node ID");
  if(p.edges.some(e=>!Array.isArray(e)||e.length!==2||e.some(v=>typeof v!=="string")))throw Error("Invalid edge");
  const nodes=p.nodes.map(({id,kind})=>({id,kind})),edges=p.edges.map(e=>[...e]);
  validateGraph(nodes,edges);
  return {version:1,nodes,edges};
}
export function encodeProject(nodes,edges){
  return JSON.stringify(decodeProject(JSON.stringify({version:1,nodes,edges})));
}
