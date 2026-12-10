# ASM-8BIT-OO

Custom 8-bit computer platform with a Python reference emulator, two-pass assembler, ASM-OOP ABI, debugger, test suite and FPGA-oriented RTL starter.

## Architecture
- Custom 8-bit CPU; 16-bit address bus; 64 KiB memory.
- Registers A, B, C, D (8-bit), X, Y, PC and SP (16-bit).
- Flags: Z (zero), N (negative), C (carry), V (overflow).
- Little-endian words; stack grows downward.
- Memory-mapped console ports: F0 output, F1 input, F2 input-ready.

## Quick start
Requires Python 3.10+.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -e .
asm8 asm examples/hello.asm -o build/hello.bin
asm8 run build/hello.bin
python -m unittest discover -s tests -v
```

Without installation use `PYTHONPATH=src python -m asm8.cli ...`.

## ISA
NOP, HALT, LDI, LDX, LDY, LDA, STA, MOV, ADD, SUB, AND, OR, XOR, CMP, INC, DEC, JMP, JZ, JNZ, JC, JNC, CALL, RET, PUSH, POP, IN, OUT, INT, LOAD, STORE, ADDI, SUBI, SHL, SHR, NOT.

Register operands A-D are encoded 0-3. Words and addresses are little-endian. See `docs/isa.md`.

## Project layout
- `src/asm8`: ISA, assembler, CPU, debugger and CLI.
- `os`, `boot`, `kernel`, `drivers`: minimal system software conventions.
- `libraries/objects`: object layout and dispatch ABI.
- `hardware`: SystemVerilog ALU/register-file starter modules.
- `examples`: runnable assembly programs.
- `tests`: automated tests.

## ASM-OOP
The CPU executes a compact assembly ISA. Object-oriented behavior is implemented by an ABI: object headers point to class descriptors; descriptors point to vtables; method calls use a documented calling convention. This repository includes the ABI and examples, not a high-level source compiler yet.

## Hardware status
The Python emulator is the executable reference implementation. RTL files provide reusable ALU/register-file modules and an integration shell; the shell is not yet a complete FPGA-ready CPU. Board-specific RAM/ROM, clocking, UART, pin constraints and full decode/control logic remain hardware integration work.

## Limitations
This is a development platform, not a secure sandbox or a cycle-accurate physical simulation. Software interrupts are recorded by the emulator; kernel interrupt dispatch is an extension point.
