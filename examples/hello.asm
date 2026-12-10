; Console output demo. Port F0 writes one byte.
.org $0200
start:
    LDI A, 'H'
    OUT $F0, A
    LDI A, 'e'
    OUT $F0, A
    LDI A, 'l'
    OUT $F0, A
    LDI A, 'l'
    OUT $F0, A
    LDI A, 'o'
    OUT $F0, A
    LDI A, 10
    OUT $F0, A
    HALT
