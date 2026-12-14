/** Bounded framebuffer probe. WebGL can be software-rendered; physical GPU unknown.
 * Never collect vendor strings or device identifiers. */
export function probeGraphics(createCanvas=()=>document.createElement("canvas")){
  const expected=[255,0,0,255];
  try {
    const canvas=createCanvas();canvas.width=1;canvas.height=1;
    const gl=canvas.getContext("webgl2",{antialias:false,preserveDrawingBuffer:false});
    if(gl){
      gl.disable(gl.DITHER);
      gl.clearColor(1,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);
      const pixel=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);
      const ok=gl.getError()===gl.NO_ERROR && expected.every((v,i)=>pixel[i]===v);
      gl.getExtension("WEBGL_lose_context")?.loseContext();
      if(ok)return {backend:"WEBGL2",status:"PASS",hardware:"UNKNOWN",pixel:[...pixel]};
    }
  } catch { /* fail to explicit CPU path, not a GPU success */ }
  return {backend:"CPU_REFERENCE",status:"FALLBACK",hardware:"UNKNOWN",pixel:expected};
}
