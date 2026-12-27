# ft231x breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes CTS, GND, RESET, RXD, TXD, VOUT · connects to U1 FT231XS / Q1 2N7002PW

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | JP11.1, U1.9 (~{CTS}) |
| 1 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.2, JP10.7, U1.16 (GND), U1.6 (GND), X1.GND, X1.MT1 (GND), X1.MT2 (GND) |
| 6 | RESET | Q1.3 (D), R6.1 |
| 5 | RXD | JP11.5, U1.4 (RXD) |
| 4 | TXD | JP10.5, U1.20 (TXD) |
| 3 | VOUT | R6.2, SJ1.2 |

## JP10 · USB bridge control

Exposes CBUS0, CBUS3, GND, RXLED, TXD, TXLED, VCC · connects to U1 FT231XS

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CBUS0 | U1.18 (CBUS0) |
| 4 | CBUS3 | U1.19 (CBUS3) |
| 7 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.2, JP1.1, U1.16 (GND), U1.6 (GND), X1.GND, X1.MT1 (GND), X1.MT2 (GND) |
| 2 | RXLED | SJ3.1, U1.17 (CBUS1) |
| 5 | TXD | JP1.4, U1.20 (TXD) |
| 1 | TXLED | SJ2.1, U1.10 (CBUS2) |
| 6 | VCC | C1.A (+), C2.1, SJ1.3, U1.15 (VCC), X1.VBUS |

## JP11 · UART receive and handshake

Access RXD with CTS, DCD, DSR, RI, RTS and 3.3V. No transmit contact on this row.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C5.1, LED1.A, LED2.A, Q1.1 (G), R5.2, SJ1.1, U1.13 (3V3OUT), U1.14 (~{RESET}), U1.3 (VCCIO) |
| 1 | CTS | JP1.2, U1.9 (~{CTS}) |
| 2 | DCD | U1.8 (~{DCD}) |
| 3 | DSR | U1.7 (~{DSR}) |
| 4 | RI | U1.5 (~{RI}) |
| 6 | RTS | U1.2 (~{RTS}) |
| 5 | RXD | JP1.5, U1.4 (RXD) |
