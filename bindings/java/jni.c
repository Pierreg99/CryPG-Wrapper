#include <jni.h>
#include "crypg_wrapper.h"
JNIEXPORT jint JNICALL Java_crypg_Wrapper_version(JNIEnv *env,jclass cls) {
    (void)env; (void)cls; return (jint)crypg_abi_version();
}
JNIEXPORT jlong JNICALL Java_crypg_Wrapper_packed(JNIEnv *env,jclass cls,jint a,jint b) {
    (void)env; (void)cls; return (jlong)crypg_add_packed(a,b);
}
