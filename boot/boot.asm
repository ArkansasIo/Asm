; Minimal boot entry point for the reference emulator.
.org $0200
boot:
    LDX $01FF
    JMP kernel_main
