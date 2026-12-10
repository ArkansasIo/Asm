# ISA Encoding

All opcodes and operands are little-endian where multi-byte. Register IDs: A=0, B=1, C=2, D=3.

| Opcode | Instruction | Encoding after opcode |
|---:|---|---|
| 00 | NOP | none |
| 01 | HALT | none |
| 10 | LDI r,imm8 | r,imm |
| 11/12 | LDX/LDY imm16 | lo,hi |
| 13/14 | LDA/STA addr16 | lo,hi |
| 15 | MOV dst,src | dst,src |
| 20-27 | ADD/SUB/AND/OR/XOR/CMP/INC/DEC r | r |
| 30-35 | JMP/JZ/JNZ/JC/JNC/CALL addr16 | lo,hi |
| 36 | RET | none |
| 37/38 | PUSH/POP r | r |
| 40 | IN r,port | r,port |
| 41 | OUT port,r | port,r |
| 42 | INT imm8 | id |
| 50 | LOAD r,addr16 | r,lo,hi |
| 51 | STORE addr16,r | lo,hi,r |
| 52/53 | ADDI/SUBI imm8 | value |
| 60/61/62 | SHL/SHR/NOT | none |

Flags: Z=bit0, N=bit1, C=bit2, V=bit3. Emulator cycle counter currently counts retired instructions, not physical clock cycles.
