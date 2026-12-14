"use strict";
self.onmessage=async ({data})=>{
  try {
    const {instance}=await WebAssembly.instantiate(data.bytes,{});
    const e=instance.exports;
    if(e.crypg_abi_version()!==1) throw Error("ABI mismatch");
    const r=e.crypg_add_packed(data.a,data.b);
    if(typeof r!=="bigint"||r>>32n) throw Error("overflow or ABI mismatch");
    self.postMessage({value:Number(BigInt.asIntN(32,r))});
  } catch(e) { self.postMessage({error:"WASM rejected: "+String(e.message).slice(0,120)}); }
};
