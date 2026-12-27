# Spark Fun LTE GNSS Breakout SARA R510 M8 S · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Modem control

SARA_INT, SARA_ON and reset accompany V_EXT, VCCIO and 3.3V. Check enable and level selection.

[Highlight B88](functional_blocks.html#B88) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C6.1, C14.1, C15.1, C16.1, C24.1, C25.1, D12.A, D13.A, D14.A, IC1.15 (VCCB), IC2.15 (VCCB), J14.2 and 22 more in the pin evidence |
| 4 | 3.3V_EN | R5.1, U5.5 (EN) |
| 8 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 120 more in the pin evidence |
| 2 | SARA_INT | Q5.3 (D), R30.1 |
| 1 | SARA_ON | R18.1, R27.1 |
| 5 | VCCIO | C22.1, C23.1, DSR_DIR0.3, IC1.1 (DIR1), IC1.16 (VCCA), IC1.7 (DIR3), IC2.16 (VCCA), IC2.2 (DIR2), IC2.7 (DIR3), JP2.3, Q5.1 (G), R29.2 and 3 more in the pin evidence |
| 7 | V_EXT | F4.2 |
| 3 | !RESET! | C9.1, R15.1, S1.3 (2), S1.4 (2), U8.2 (A) |

## SERIAL0 · Modem serial

RX and TX share the row with CTS, RTS, DCD, DSR, DTR and RI. Check logic domain.

[Highlight B89](functional_blocks.html#B89) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C14.1, C15.1, C16.1, C24.1, C25.1, D12.A, D13.A, D14.A, IC1.15 (VCCB), IC2.15 (VCCB), J5.6 and 22 more in the pin evidence |
| 9 | CTS | CTS0.2, IC1.12 (B3) |
| 6 | DCD | DCD0.2, IC2.13 (B2), RX2.2 |
| 8 | DSR | DSR0.2, IC2.11 (B4), RTS2.2 |
| 5 | DTR | DTR0.2, IC2.14 (B1), R17.2, TX2.2 |
| 10 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 120 more in the pin evidence |
| 7 | RI | CTS2.2, IC2.12 (B3), RI0.2 |
| 4 | RTS | IC1.11 (B4), R19.2, RTS0.2 |
| 3 | RX | D9.C, IC1.14 (B1), RX0.2 |
| 2 | TX | D7.C, IC1.13 (B2), TX0.2 |

## J14 · SARA I2C

SARA_SCL and SARA_SDA share this row with 3.3V and GND. Check translation and pulls.

[Highlight B90](functional_blocks.html#B90) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C6.1, C14.1, C15.1, C16.1, C24.1, C25.1, D12.A, D13.A, D14.A, IC1.15 (VCCB), IC2.15 (VCCB), J5.6 and 22 more in the pin evidence |
| 1 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 120 more in the pin evidence |
| 4 | SARA_SCL | R4.1, U7.P6 (SCL2) |
| 3 | SARA_SDA | R1.1, U7.P5 (SDA2) |

## J19 · Drain access

Net-(Q3-D) to Q3.

[Highlight B91](functional_blocks.html#B91) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$36 | Q3.3 (D), R35.1, R39.1 |

## J13 · Drain access

Net-(Q1-D) to Q1.

[Highlight B92](functional_blocks.html#B92) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$33 | Q1.3 (D), R33.1, R38.1 |
