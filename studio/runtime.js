"use strict";
const form=document.getElementById("wasm-form");
let busy=false;
form.addEventListener("submit",async event=>{
  event.preventDefault();
  if(busy)return;
  const output=document.getElementById("wasm-result");
  const file=document.getElementById("wasm-file").files[0];
  const values=["wasm-a","wasm-b"].map(id=>document.getElementById(id).value.trim());
  if(!file||file.size>16*1024*1024||values.some(v=>!/^[-+]?\d+$/.test(v)||Number(v)<-2147483648||Number(v)>2147483647)){
    output.textContent="Select a trusted WASM file up to 16 MiB and two int32 values.";return;
  }
  busy=true;
  let worker,timer;
  const stop=()=>{clearTimeout(timer);if(worker)worker.terminate();busy=false;};
  try {
    const bytes=await file.arrayBuffer();
    worker=new Worker("runtime-worker.js");
    timer=setTimeout(()=>{stop();output.textContent="WASM execution timed out";},3000);
    worker.onmessage=({data})=>{stop();output.textContent=data.error||String(data.value);};
    worker.onerror=()=>{stop();output.textContent="Worker failed; use a local HTTP server.";};
    worker.postMessage({bytes,a:Number(values[0]),b:Number(values[1])},[bytes]);
  }catch(e){stop();output.textContent="Unable to start worker; use a local HTTP server.";}
});
