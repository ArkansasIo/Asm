# ASM-OOP Object ABI

Objects are represented by memory structures and calling conventions; the base CPU does not have a native object opcode.

## Instance layout
- Offset +0: class descriptor pointer, little-endian 16-bit.
- Offset +2 onward: instance fields.

## Class descriptor
- Offset +0: vtable pointer (16-bit).
- Offset +2: instance size in bytes, including header.
- Offset +3: method count.

## Vtable
Each slot is a 16-bit little-endian method address.

## Calling convention
- X contains the object address on entry by convention.
- A is the 8-bit return value.
- B, C and D are caller-saved scratch registers.
- Stack grows down from $01FF.
- CALL/RET provide subroutine calls.

## Dynamic dispatch status
The ISA currently lacks an indirect CALL instruction. A direct method call can be made with CALL, as shown in examples/oop_counter.asm. True virtual dispatch requires a compiler-generated trampoline or a future CALLX instruction. The example is an ABI data-layout demonstration, not a dynamic-dispatch implementation.
