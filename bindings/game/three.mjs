import {createGameCounter} from "./adapter.mjs";
/** Bind a Three.js Object3D local X coordinate to checked integer ABI units.
 * Caller owns the Object3D and scene lifecycle. No rendering or physics claims. */
export function bindThreePosition(wrapper,object){
  if(!object?.isObject3D || typeof object.position?.setX!=="function")throw TypeError("Three.js Object3D required");
  const counter=createGameCounter(wrapper,object.position.x);
  return Object.freeze({
    update(delta){const next=counter.update(delta);object.position.setX(next);return next;},
    reset(value=0){const next=counter.reset(value);object.position.setX(next);return next;},
    get value(){return counter.value;}
  });
}
