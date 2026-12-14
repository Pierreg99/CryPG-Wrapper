<?php
declare(strict_types=1);
final class Wrapper {
    private FFI $lib;
    public function __construct(string $path) {
        if (PHP_INT_SIZE !== 8 || !str_starts_with($path, '/')) throw new InvalidArgumentException('64-bit PHP, trusted absolute Unix path required');
        $this->lib=FFI::cdef('uint32_t crypg_abi_version(void); int64_t crypg_add_packed(int32_t,int32_t);',$path);
        if ($this->lib->crypg_abi_version()!==1) throw new RuntimeException('ABI mismatch');
    }
    public function add(int $a,int $b): int {
        foreach ([$a,$b] as $v) if ($v < -2147483648 || $v > 2147483647) throw new RangeException('int32 required');
        $r=$this->lib->crypg_add_packed($a,$b);
        if (($r>>32)!==0) throw new OverflowException();
        $v=$r&0xffffffff;
        return $v>=0x80000000 ? $v-0x100000000 : $v;
    }
}
