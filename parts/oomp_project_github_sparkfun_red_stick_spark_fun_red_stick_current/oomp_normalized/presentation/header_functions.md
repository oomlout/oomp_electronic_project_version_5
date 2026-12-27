# Spark Fun Red Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check FTS31XS-U value against FT231XS library device.

## JP8 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO, VCC · connects to U2 ATMEGA328P_TQFP

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C3.2, C5.2, C6.2, C7.2, C8.2, C9.C (-), C10.C (-), C11.2, D2.C, D3.C, JP1.GND, JP2.9 and 13 more in the pin evidence |
| 4 | RXI | JP2.11, R5.2, U2.30 (PD0(RXD)) |
| 3 | TXO | JP2.12, R6.2, U2.31 (PD1(TXD)) |
| 1 | VCC | C3.1, C6.1, C10.A (+), D4.C, JP3.1, R2.2, R3.2, R7.2, U2.18 (AVCC), U2.4 (VCC), U2.6 (VCC), U3.1 (EN) and 1 more in the pin evidence |

## JP5 · Additional analog inputs

A6 and A7 extend the A0 to A5 row on JP3.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U2.19 (ADC6) |
| 2 | A7 | U2.22 (ADC7) |

## JP6 · Battery access

Access the battery connections · Exposes GND, VBAT

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C5.2, C6.2, C7.2, C8.2, C9.C (-), C10.C (-), C11.2, D2.C, D3.C, JP1.GND, JP2.9 and 13 more in the pin evidence |
| 2 | VBAT | JP7.2, Q1.3 (D) |
