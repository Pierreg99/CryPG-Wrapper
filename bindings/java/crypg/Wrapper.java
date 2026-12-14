package crypg;
public final class Wrapper {
    static { System.loadLibrary("crypg_jni"); }
    private static native int version();
    private static native long packed(int a,int b);
    public static int add(int a,int b) {
        if(version()!=1) throw new IllegalStateException("ABI mismatch");
        long r=packed(a,b);
        if((r>>>32)!=0) throw new ArithmeticException("overflow");
        return (int)r;
    }
}
