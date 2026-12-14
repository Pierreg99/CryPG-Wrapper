import {validateGraph} from "./graph.mjs";
const nodes=[],edges=[];let serial=0;
const el=id=>document.getElementById(id);
function render(){
  const list=el("graph-nodes");list.replaceChildren();
  for(const n of nodes){const li=document.createElement("li");li.textContent=n.id+" · "+n.kind;list.append(li);}
  const links=el("graph-edges");links.replaceChildren();
  for(const e of edges){const li=document.createElement("li");li.textContent=e.join(" → ");links.append(li);}
  for(const id of ["graph-from","graph-to"]){el(id).replaceChildren();for(const n of nodes){const o=document.createElement("option");o.value=n.id;o.textContent=n.id+" · "+n.kind;el(id).append(o);}}
  el("graph-result").textContent=validateGraph(nodes,edges).join(" → ")||"Empty graph";
}
el("graph-add").addEventListener("click",()=>{if(nodes.length>=32)return;nodes.push({id:"n"+(++serial),kind:el("graph-kind").value});render();});
el("graph-connect").addEventListener("click",()=>{const edge=[el("graph-from").value,el("graph-to").value];try{validateGraph(nodes,[...edges,edge]);edges.push(edge);render();}catch(e){el("graph-result").textContent=e.message;}});
el("graph-reset").addEventListener("click",()=>{nodes.length=0;edges.length=0;render();});
render();
