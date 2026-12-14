import {validateGraph} from "./graph.mjs";
import {decodeProject,encodeProject} from "./project.mjs";
const nodes=[],edges=[];let serial=0;
const el=id=>document.getElementById(id);
function render(){
  const list=el("graph-nodes");list.replaceChildren();
  for(const n of nodes){const li=document.createElement("li");li.textContent=n.id+" · "+n.kind;list.append(li);}
  const links=el("graph-edges");links.replaceChildren();
  for(const e of edges){const li=document.createElement("li");li.textContent=e.join(" → ");links.append(li);}
  for(const id of ["graph-from","graph-to"]){el(id).replaceChildren();for(const n of nodes){const o=document.createElement("option");o.value=n.id;o.textContent=n.id+" · "+n.kind;el(id).append(o);}}
  const order=validateGraph(nodes,edges);
  draw(order);
  el("graph-result").textContent=order.join(" → ")||"Empty graph";
}
el("graph-add").addEventListener("click",()=>{if(nodes.length>=32)return;nodes.push({id:"n"+(++serial),kind:el("graph-kind").value});render();});
el("graph-connect").addEventListener("click",()=>{const edge=[el("graph-from").value,el("graph-to").value];try{validateGraph(nodes,[...edges,edge]);edges.push(edge);render();}catch(e){el("graph-result").textContent=e.message;}});
el("graph-reset").addEventListener("click",()=>{nodes.length=0;edges.length=0;render();});
el("project-export").addEventListener("click",()=>{el("project-json").value=encodeProject(nodes,edges);el("project-status").textContent="Exported";});
el("project-import").addEventListener("click",()=>{try{const p=decodeProject(el("project-json").value);nodes.splice(0,nodes.length,...p.nodes);edges.splice(0,edges.length,...p.edges);serial=Math.max(0,...nodes.map(n=>Number(n.id.slice(1))));render();el("project-status").textContent="Imported";}catch(e){el("project-status").textContent=e.message;}});
render();

function draw(order){
  const ns="http://www.w3.org/2000/svg";
  const svg=document.createElementNS(ns,"svg");
  svg.setAttribute("viewBox","0 0 640 "+Math.max(120,Math.ceil(nodes.length/4)*100));
  svg.setAttribute("role","img");svg.setAttribute("aria-label","Pipeline graph");
  const pos=new Map(order.map((id,i)=>[id,[12+(i%4)*156,14+Math.floor(i/4)*100]]));
  const make=(tag,attrs,text)=>{const e=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);if(text)e.textContent=text;svg.append(e);};
  for(const [a,b] of edges){const [x,y]=pos.get(a),[u,v]=pos.get(b);make("path",{d:"M"+(x+70)+" "+(y+48)+" L"+(u+70)+" "+v,stroke:"#67e8f9","stroke-width":2,fill:"none"});}
  for(const n of nodes){const [x,y]=pos.get(n.id);make("rect",{x,y,width:140,height:48,rx:7,fill:"#173047",stroke:"#38bdf8"});make("text",{x:x+10,y:y+29,fill:"#e0f2fe","font-size":13},n.id+" · "+n.kind);}
  el("graph-canvas").replaceChildren(svg);
}
