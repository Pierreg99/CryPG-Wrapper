#include "crypg.hpp"
#include <cassert>
#include <climits>
int main() {
    assert(crypg::add(20, 22) == 42);
    try { crypg::add(INT_MAX, 1); } catch (const std::overflow_error&) { return 0; }
    return 1;
}
