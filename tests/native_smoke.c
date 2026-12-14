#include "crypg_wrapper.h"
#include <assert.h>
#include <limits.h>
int main(void) {
    assert(crypg_abi_version() == 1);
    crypg_add_result r = crypg_add(20, 22);
    assert(r.status == 0 && r.value == 42);
    assert(crypg_add(INT32_MAX, 1).status == 1);
    return 0;
}
