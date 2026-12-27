# ZED F9 P NEO D9 S Combo · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J10 · I2C access

SDA and SCL parallel the other four-contact row with 3.3V and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C5.2, C6.1, C8.2, C9.1, C10.2, C11.2, D3.A, I2C0.2, J2.2, J4.2 and 11 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C8.1, C9.2, C10.1, C11.1, D1.2 and 89 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, J9.4, R4.2, R7.1, R20.2 |
| 3 | SDA | J2.3, J4.3, J9.3, R2.2, R8.1, R19.2 |

## J9 · I2C access

SDA and SCL parallel the other four-contact row with 3.3V and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C5.2, C6.1, C8.2, C9.1, C10.2, C11.2, D3.A, I2C0.2, J2.2, J4.2 and 11 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C8.1, C9.2, C10.1, C11.1, D1.2 and 89 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, J10.4, R4.2, R7.1, R20.2 |
| 3 | SDA | J2.3, J4.3, J10.3, R2.2, R8.1, R19.2 |

## J7 · NEO serial

RXD1_NEO and TXD1_NEO plus RXD2_NEO and TXD2_NEO reach U1. Check ANT_PWR.

[Highlight B52](functional_blocks.html#B52) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ANT_PWR | L1.2 |
| 5 | EXT_INT_NEO | R31.2 |
| 4 | RXD1_NEO | R6.2 |
| 2 | RXD2_NEO | R5.2, TX2-RX2.2 |
| 3 | TXD1_NEO | R3.2 |
| 1 | TXD2_NEO | R11.2, RX2-TX2.2 |

## J8 · ZED serial

RXD1_ZED and TXD1_ZED plus RXD2_ZED and TXD2_ZED reach U4. Check reset.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | EXT_INT_ZED | R30.2 |
| 3 | RXD1_ZED | R22.2 |
| 1 | RXD2_ZED | R18.2, RX2-TX2.1 |
| 4 | TXD1_ZED | R21.2 |
| 2 | TXD2_ZED | R17.2, TX2-RX2.1 |
| 6 | ~{RESET} | U1.8 (~{RESET}), U4.49 (~{RESET}) |

## J5 · Receiver status

3.3V to U1. 5V to U2. GEO to R24. GND to U1. RTK to LED2. TP to R25. TX_RDY to R26.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C5.2, C6.1, C8.2, C9.1, C10.2, C11.2, D3.A, I2C0.2, J2.2, J4.2 and 11 more in the pin evidence |
| 3 | 5V | C2.1, D5.C, D6.C, U2.1 (IN), U2.3 (EN) |
| 5 | GEO | R24.2, R28.2 |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C8.1, C9.2, C10.1, C11.1, D1.2 and 89 more in the pin evidence |
| 4 | RTK | LED2.C, R23.2 |
| 6 | TP | R25.2, R29.2 |
| 7 | TX_RDY | R26.2 |
