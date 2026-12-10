; ASM-OOP ABI layout demonstration: Counter instance at $0320.
; Class descriptor at $0300; vtable at $0310; increment method at $0220.
.org $0200
start:
    LDI A, 0
    STA $0322
    CALL increment
    LDA $0322
    ADDI 48
    OUT $F0, A
    LDI A, 10
    OUT $F0, A
    HALT
.org $0220
increment:
    LDA $0322
    ADDI 1
    STA $0322
    RET
.org $0300
counter_class:
    .word $0310
    .byte 3, 1
.org $0310
counter_vtable:
    .word increment
.org $0320
counter_object:
    .word counter_class
    .byte 0
