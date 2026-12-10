# Architecture

Custom 8-bit CPU, 16-bit address bus, 64 KiB flat memory. General registers A-D are 8-bit; X/Y/PC/SP are 16-bit. Stack begins at $01FF and grows toward lower addresses. Words are little-endian.

Memory conventions: $0000-$00FF zero-page/reserved; $0100-$01FF stack; $0200-$EFFF program/RAM; $F000-$FEFF expansion; $FF00-$FFFF ROM-reserved. The reference emulator uses a flat writable array for simplicity.

The emulator is the reference behavior. Hardware RTL is currently a starter, not a complete synthesized core.
