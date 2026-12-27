# Adafruit RS 232 Full Pinout Level Shifter Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes CTS, DCD, DSR, DTR, GND, RI, RTS and more · connects to IC1 MAX3243CAI

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | CTS | IC1.19 (R1OUT) |
| 3 | DCD | IC1.15 (R5OUT) |
| 7 | DSR | IC1.17 (R3OUT) |
| 6 | DTR | IC1.14 (T1IN), R3.2 |
| 2 | GND | C2.1, C3.1, C17.2, IC1.25 (GND), X2.5 |
| 10 | RI | IC1.18 (R2OUT) |
| 8 | RTS | IC1.12 (T3IN), R5.2 |
| 4 | RXD | IC1.16 (R4OUT) |
| 5 | TXD | IC1.13 (T2IN), R4.2 |
| 1 | VCC | C17.1, IC1.26 (VCC), R1.1, R2.1, R3.1, R4.1, R5.1 |
| 12 | ~{FORCEOFF} | IC1.22 (~{FORCEOFF}), R1.2 |
| 11 | ~{INVALID} | IC1.21 (~{INVALID}) |
