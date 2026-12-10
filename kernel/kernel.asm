; Minimal kernel console banner.
.org $0240
kernel_main:
    LDI A, 'A'
    OUT $F0, A
    LDI A, 'S'
    OUT $F0, A
    LDI A, 'M'
    OUT $F0, A
    LDI A, '8'
    OUT $F0, A
    LDI A, 10
    OUT $F0, A
    HALT
