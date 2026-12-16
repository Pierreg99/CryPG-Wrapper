"""Native EGL/GLES2 runtime fallback without development headers.
Software implementations may pass; hardware acceleration remains UNKNOWN.
Run only on trusted local CI system libraries.
"""
import ctypes as C
import ctypes.util
import os
import sys

def main():
    os.environ.setdefault("EGL_PLATFORM","surfaceless")
    try:
        egl=C.CDLL("libEGL.so.1")
        gl=C.CDLL("libGLESv2.so.2")
    except OSError:
        print("BLOCKED: EGL/GLES runtime libraries unavailable")
        return 77
    P,I,U=C.c_void_p,C.c_int32,C.c_uint32
    def bind(lib,name,result,*args):
        fn=getattr(lib,name)
        fn.restype=result;fn.argtypes=args
        return fn
    get=bind(egl,"eglGetDisplay",P,P)
    init=bind(egl,"eglInitialize",U,P,C.POINTER(I),C.POINTER(I))
    api=bind(egl,"eglBindAPI",U,U)
    choose=bind(egl,"eglChooseConfig",U,P,C.POINTER(I),C.POINTER(P),I,C.POINTER(I))
    surface=bind(egl,"eglCreatePbufferSurface",P,P,P,C.POINTER(I))
    context=bind(egl,"eglCreateContext",P,P,P,P,C.POINTER(I))
    current=bind(egl,"eglMakeCurrent",U,P,P,P,P)
    destroy_s=bind(egl,"eglDestroySurface",U,P,P)
    destroy_c=bind(egl,"eglDestroyContext",U,P,P)
    terminate=bind(egl,"eglTerminate",U,P)
    disable=bind(gl,"glDisable",None,U)
    color=bind(gl,"glClearColor",None,*([C.c_float]*4))
    clear=bind(gl,"glClear",None,U)
    read=bind(gl,"glReadPixels",None,I,I,I,I,U,U,P)
    error=bind(gl,"glGetError",U)
    egl_error=bind(egl,"eglGetError",I)
    d=get(None)
    if not d or not init(d,None,None):
        print("BLOCKED: EGL runtime display unavailable; EGL error",hex(egl_error()))
        return 77
    s=c=None
    try:
        attrs=(I*13)(0x3033,1,0x3040,4,0x3024,8,0x3023,8,0x3022,8,0x3021,8,0x3038)
        cfg=P();n=I()
        if not api(0x30A0) or not choose(d,attrs,C.byref(cfg),1,C.byref(n)) or n.value<1:
            print("BLOCKED: EGL runtime configuration unavailable");return 77
        s=surface(d,cfg,(I*5)(0x3057,1,0x3056,1,0x3038))
        c=context(d,cfg,None,(I*3)(0x3098,2,0x3038))
        if not s or not c or not current(d,s,s,c):
            print("BLOCKED: EGL runtime context unavailable");return 77
        pixel=(C.c_ubyte*4)()
        disable(0x0BD0);color(1,0,0,1);clear(0x4000)
        read(0,0,1,1,0x1908,0x1401,pixel)
        if error()!=0 or list(pixel)!=[255,0,0,255]:
            raise RuntimeError("native framebuffer mismatch")
        print("Native EGL/GLES runtime framebuffer readback passed; physical acceleration UNKNOWN")
        return 0
    finally:
        current(d,None,None,None)
        if c:destroy_c(d,c)
        if s:destroy_s(d,s)
        terminate(d)
if __name__=="__main__":sys.exit(main())
