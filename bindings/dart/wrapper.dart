import 'dart:ffi';
typedef _NativeAdd = Int64 Function(Int32, Int32);
typedef _DartAdd = int Function(int, int);
class Wrapper {
  final DynamicLibrary library;
  Wrapper(this.library);
  int add(int a,int b) {
    if ([a,b].any((v)=>v < -2147483648 || v > 2147483647)) throw RangeError('int32 required');
    if(library.lookupFunction<Uint32 Function(),int Function()>('crypg_abi_version')()!=1) throw StateError('ABI mismatch');
    final r=library.lookupFunction<_NativeAdd,_DartAdd>('crypg_add_packed')(a,b);
    if(r >> 32 != 0) throw StateError('overflow');
    final v=r & 0xffffffff;
    return v >= 0x80000000 ? v-0x100000000 : v;
  }
}
