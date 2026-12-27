# GNSS DAN-F10N · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RXD, TXD · connects to U6 DAN-F10N

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C15.1, C16.1, C17.1, D5.2 (A), J5.6 (Pin_6), JP1.1 (A), JP2.2 (B), U3.5 (VOUT), U6.52 (VCC), U6.53 (VCC) |
| 6 | GND | BT1.-, C1.2, C2.2, C7.2, C9.2, C10.1, C14.2, C15.2, C16.2, C17.2, D1.1 (K), D4.1 (A1) and 47 more in the pin evidence |
| 3 | RXD | R3.1, U6.9 (RXD) |
| 2 | TXD | JP10.2 (B), U6.10 (TXD) |
| 1 | unconnected-(J2-Pin_1-Pad1) | — |
| 5 | unconnected-(J2-Pin_5-Pad5) | — |

## J5 · Clock output

Access the timing signal · Exposes 3.3V, 3V3_EN, 5V, EXTINT, GND, PPS, ~{RESET} and more · connects to U6 DAN-F10N / U3 RT9080-3.3

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C15.1, C16.1, C17.1, D5.2 (A), J2.4 (Pin_4), JP1.1 (A), JP2.2 (B), U3.5 (VOUT), U6.52 (VCC), U6.53 (VCC) |
| 4 | 3V3_EN | R12.1, U3.3 (EN) |
| 7 | 5V | D3.2 (A) |
| 5 | EXTINT | U6.17 (EXTINT) |
| 8 | GND | BT1.-, C1.2, C2.2, C7.2, C9.2, C10.1, C14.2, C15.2, C16.2, C17.2, D1.1 (K), D4.1 (A1) and 47 more in the pin evidence |
| 2 | PPS | JP3.2 (B), U6.20 (TIMEPULSE) |
| 3 | ~{RESET} | U6.16 (~{RESET}) |
| 1 | ~{SAFEBOOT} | U6.18 (~{SAFEBOOT}) |
