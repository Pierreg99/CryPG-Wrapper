export async function loadWrapper(bytes) {
  const {instance} = await WebAssembly.instantiate(bytes, {});
  const e=instance.exports;
  if(e.crypg_abi_version()!==1) throw new Error("ABI mismatch");
  return Object.freeze({add(a,b) {
    for(const v of [a,b]) if(!Number.isInteger(v)||v < -2147483648||v > 2147483647) throw new RangeError("int32 required");
    const r=e.crypg_add_packed(a,b);
    if(r>>32n) throw new RangeError("overflow");
    return Number(BigInt.asIntN(32,r));
  }});
}
