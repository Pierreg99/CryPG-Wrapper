export function validateGraph(nodes,edges){
  if(!Array.isArray(nodes)||!Array.isArray(edges)||nodes.length>32||edges.length>64)throw Error("Graph limit");
  const ids=new Set(nodes.map(n=>n.id));
  if(ids.size!==nodes.length||nodes.some(n=>typeof n.id!=="string"||!["source","validate","generate","output"].includes(n.kind)))throw Error("Invalid node");
  const incoming=new Map(nodes.map(n=>[n.id,0])), next=new Map(nodes.map(n=>[n.id,[]]));
  for(const [a,b] of edges){if(!ids.has(a)||!ids.has(b)||a===b||next.get(a).includes(b))throw Error("Invalid edge");next.get(a).push(b);incoming.set(b,incoming.get(b)+1);}
  const queue=[...ids].filter(x=>incoming.get(x)===0),order=[];
  while(queue.length){const a=queue.shift();order.push(a);for(const b of next.get(a)){incoming.set(b,incoming.get(b)-1);if(incoming.get(b)===0)queue.push(b);}}
  if(order.length!==nodes.length)throw Error("Cycle");
  return order;
}
