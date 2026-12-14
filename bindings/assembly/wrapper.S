/* ELF x86-64 System V ABI; link with trusted wrapper_core. */
.text
.globl crypg_asm_add_packed
.type crypg_asm_add_packed,@function
crypg_asm_add_packed:
    jmp crypg_add_packed@PLT
.size crypg_asm_add_packed,.-crypg_asm_add_packed
.section .note.GNU-stack,"",@progbits
