import 'dart:ffi';
import '../bindings/dart/wrapper.dart';
void main(List<String> args) {
  final w=Wrapper(DynamicLibrary.open(args.single));
  if(w.add(20,22)!=42 || w.add(-42,2)!=-40) throw StateError('ABI mismatch');
  try { w.add(2147483647,1); } on StateError { print('Dart FFI smoke passed'); return; }
  throw StateError('overflow accepted');
}
