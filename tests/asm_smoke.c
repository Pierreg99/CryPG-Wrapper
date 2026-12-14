#include <stdint.h>
#include <assert.h>
extern int64_t crypg_asm_add_packed(int32_t,int32_t);
int main(void) {
    assert((uint32_t)crypg_asm_add_packed(-42,2)==(uint32_t)-40);
    assert(crypg_asm_add_packed(INT32_MAX,1)==(INT64_C(1)<<32));
}
