; Print 5 through 1 using a loop.
.org $0200
    LDI B, 5
loop:
    MOV A, B
    ADDI 48
    OUT $F0, A
    LDI A, 10
    OUT $F0, A
    DEC B
    MOV A, B
    LDI C, 0
    CMP C
    JNZ loop
    HALT
