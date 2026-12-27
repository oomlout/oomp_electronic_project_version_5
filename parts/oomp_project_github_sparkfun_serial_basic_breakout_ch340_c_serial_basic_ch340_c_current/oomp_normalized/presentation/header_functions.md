# Serial Basic CH340C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO, VCC, ~{CTS}, ~{DTR} · connects to U5 CH340C

[Highlight B3](functional_blocks.html#d44969/B3) · Physical role `connector/header/uart_six`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C5.2, C9.2, J2.GND, J2.GND2 (GND), R1.1, R4.1, U1.2 (GND), U5.1 (GND) |
| 5 | RXI | LED1.C, U5.3 (RXI) |
| 4 | TXO | LED2.C, U5.2 (TXO) |
| 3 | VCC | JP1.2, U5.16 (VCC) |
| 2 | ~{CTS} | U5.9 (~{CTS}) |
| 6 | ~{DTR} | U5.13 (~{DTR}) |
