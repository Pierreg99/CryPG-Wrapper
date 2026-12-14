#ifndef CRYPG_WRAPPER_H
#define CRYPG_WRAPPER_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
typedef struct { int32_t status; int32_t value; } crypg_add_result;
uint32_t crypg_abi_version(void);
crypg_add_result crypg_add(int32_t a, int32_t b);
int64_t crypg_add_packed(int32_t a, int32_t b);
#ifdef __cplusplus
}
#endif
#endif
