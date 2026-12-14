/* Native EGL/GLES readback. A software renderer may satisfy this test. */
#include <EGL/egl.h>
#include <GLES2/gl2.h>
#include <stdio.h>
int main(void) {
    EGLDisplay d=eglGetDisplay(EGL_DEFAULT_DISPLAY);
    if(d==EGL_NO_DISPLAY || !eglInitialize(d,NULL,NULL)){puts("BLOCKED: EGL display unavailable");return 77;}
    EGLConfig cfg; EGLint n=0;
    const EGLint attrs[]={EGL_SURFACE_TYPE,EGL_PBUFFER_BIT,EGL_RENDERABLE_TYPE,EGL_OPENGL_ES2_BIT,EGL_RED_SIZE,8,EGL_GREEN_SIZE,8,EGL_BLUE_SIZE,8,EGL_ALPHA_SIZE,8,EGL_NONE};
    const EGLint surfattrs[]={EGL_WIDTH,1,EGL_HEIGHT,1,EGL_NONE};
    const EGLint ctxattrs[]={EGL_CONTEXT_CLIENT_VERSION,2,EGL_NONE};
    EGLSurface s=EGL_NO_SURFACE; EGLContext c=EGL_NO_CONTEXT;
    int result=77;
    if(!eglBindAPI(EGL_OPENGL_ES_API)||!eglChooseConfig(d,attrs,&cfg,1,&n)||n<1)goto cleanup;
    s=eglCreatePbufferSurface(d,cfg,surfattrs);
    c=eglCreateContext(d,cfg,EGL_NO_CONTEXT,ctxattrs);
    if(s==EGL_NO_SURFACE||c==EGL_NO_CONTEXT||!eglMakeCurrent(d,s,s,c))goto cleanup;
    unsigned char pixel[4]={0};
    glDisable(GL_DITHER);glClearColor(1,0,0,1);glClear(GL_COLOR_BUFFER_BIT);
    glReadPixels(0,0,1,1,GL_RGBA,GL_UNSIGNED_BYTE,pixel);
    result=(glGetError()==GL_NO_ERROR&&pixel[0]==255&&pixel[1]==0&&pixel[2]==0&&pixel[3]==255)?0:1;
    if(result==0)puts("Native EGL/GLES framebuffer readback passed; physical acceleration UNKNOWN");
    else fputs("Native framebuffer mismatch\n",stderr);
cleanup:
    eglMakeCurrent(d,EGL_NO_SURFACE,EGL_NO_SURFACE,EGL_NO_CONTEXT);
    if(c!=EGL_NO_CONTEXT)eglDestroyContext(d,c);
    if(s!=EGL_NO_SURFACE)eglDestroySurface(d,s);
    eglTerminate(d);
    if(result==77)puts("BLOCKED: EGL pbuffer/context unavailable");
    return result;
}
