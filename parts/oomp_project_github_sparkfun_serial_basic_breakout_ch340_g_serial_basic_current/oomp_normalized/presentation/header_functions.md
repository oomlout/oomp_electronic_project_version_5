# Serial Basic CH340G · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO, VCC, ~{CTS}, ~{DTR} · connects to U2 CH340G

[Highlight B3](functional_blocks.html#dac161/B3) · Physical role `connector/header/uart_six`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, J1.GND, U1.2 (GND), U2.1 (GND), U4.3 (P$V-), Y2.2 (GND), Y2.4 (GND) |
| 5 | RXI | U2.3 (RXD), U4.1 (A), U4.2 (B) |
| 4 | TXO | D1.C, U2.2 (TXD) |
| 3 | VCC | C3.1, JP1.2, R2.2, R3.2, U2.16 (VCC), U4.5 (P$V+) |
| 2 | ~{CTS} | U2.9 (~{CTS}) |
| 6 | ~{DTR} | U2.13 (~{DTR}) |
