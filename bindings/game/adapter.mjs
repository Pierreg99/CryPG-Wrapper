/** Framework-neutral game state adapter using the trusted WASM ABI.
 * Does not import or claim integration with a particular game engine. */
export function createGameCounter(wrapper,initial=0){
  if(!wrapper||typeof wrapper.add!=="function")throw TypeError("wrapper required");
  const check=v=>{if(!Number.isInteger(v)||v < -2147483648||v > 2147483647)throw RangeError("int32 required");return v;};
  let value=check(initial);
  return Object.freeze({
    get value(){return value;},
    update(delta){const next=check(wrapper.add(value,check(delta)));value=next;return value;},
    reset(next=0){value=check(next);return value;}
  });
}
