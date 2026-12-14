package wrapper
/*
#cgo CFLAGS: -I${SRCDIR}/../../include
#cgo LDFLAGS: -L${SRCDIR}/../../target/debug -lwrapper_core
#include "crypg_wrapper.h"
*/
import "C"
import "errors"
func Add(a,b int32)(int32,error) {
    if C.crypg_abi_version()!=1 {return 0,errors.New("ABI mismatch")}
    r:=C.crypg_add_packed(C.int32_t(a),C.int32_t(b))
    if int64(r)>>32!=0 {return 0,errors.New("overflow")}
    return int32(r),nil
}
