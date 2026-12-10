# I/O device map

- Port $F0: console output; writes one byte.
- Port $F1: console input; returns next byte or zero when empty.
- Port $F2: input-ready status (1 if input queue is non-empty).

The emulator implements these ports. Physical UART, keyboard, timer and video drivers depend on the selected FPGA board.
