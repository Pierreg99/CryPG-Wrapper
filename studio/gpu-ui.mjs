import {probeGraphics} from "./gpu.mjs";
document.getElementById("graphics-probe").addEventListener("click",()=>{
 const r=probeGraphics();
 document.getElementById("graphics-result").textContent=r.backend+" · "+r.status+" · hardware "+r.hardware;
});
