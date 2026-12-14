using System;
using System.Runtime.InteropServices;
public static class Wrapper {
    [DllImport("wrapper_core", CallingConvention=CallingConvention.Cdecl)]
    private static extern uint crypg_abi_version();
    [DllImport("wrapper_core", CallingConvention=CallingConvention.Cdecl)]
    private static extern long crypg_add_packed(int a, int b);
    public static int Add(int a, int b) {
        if (crypg_abi_version()!=1) throw new InvalidOperationException("ABI mismatch");
        long r=crypg_add_packed(a,b);
        if ((r >> 32)!=0) throw new OverflowException();
        return unchecked((int)r);
    }
}
