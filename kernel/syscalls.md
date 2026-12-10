# System call reservations

INT imm8 currently records an interrupt ID in the emulator; it does not vector into a handler. Reserved ABI identifiers:
- 01: console write (A)
- 02: console read (returns A)
- 10: allocate memory (X=size; returns X=address)
- 20: yield process
- 21: terminate process

These are interface reservations, not implemented kernel services.
