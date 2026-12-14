#pragma once
#include "crypg_wrapper.h"
#include <stdexcept>
namespace crypg {
inline int32_t add(int32_t a, int32_t b) {
    auto r = crypg_add(a, b);
    if (r.status != 0) throw std::overflow_error("CryPG add overflow");
    return r.value;
}
}
