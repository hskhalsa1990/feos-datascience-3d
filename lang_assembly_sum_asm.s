# x86-64 SysV: double sum of an array passed via xmm math is complex; this
# routine sums an array of int64 values. Used by assembly/summary.c.
# long long sum_i64(const long long *a, long n)
    .text
    .globl sum_i64
sum_i64:
    xorq %rax, %rax          # acc = 0
    xorq %rcx, %rcx          # i = 0
.Lloop:
    cmpq %rsi, %rcx
    jge  .Ldone
    addq (%rdi,%rcx,8), %rax
    incq %rcx
    jmp  .Lloop
.Ldone:
    ret
    .section .note.GNU-stack,"",@progbits
