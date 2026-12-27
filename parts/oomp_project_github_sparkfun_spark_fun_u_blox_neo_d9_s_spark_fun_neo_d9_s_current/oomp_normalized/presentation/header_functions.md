# Spark Fun NEO D9 S · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · Mode select I/O

RXD2 and TXD2 share J5. RXD1, TXD1, SCL and SDA share the SPI interface with J7.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.1, C4.1, C5.2, C6.1, I2C0.2, J2.2, J4.2, J7.3, PWR\0.2, U1.22 (V_BKCP), U1.23 (VCC), U1.7 (V_USB) and 2 more in the pin evidence |
| 2 | 5V | C2.1, D2.5, J3.VBUS1 (VBUS), J3.VBUS2 (VBUS), U2.1 (IN), U2.3 (EN) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, D1.2, D2.2, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND@3 (GND) and 16 more in the pin evidence |
| 8 | RXD1/PICO | J7.6, R6.2 |
| 4 | RXD2 | J5.4, R5.2 |
| 9 | SCL/SCK | J2.4, J4.4, J7.1, R4.2, R7.1 |
| 6 | SDA/~{CS} | J2.3, J4.3, J7.2, R2.2, R8.1 |
| 7 | TXD1/POCI | J7.5, R3.2 |
| 5 | TXD2 | J5.5, R11.2 |

## J7 · Mode select I/O

RXD1 and TXD1 share SPI data. SCL/SCK and SDA/CS are mode dependent. Check ANT_PWR and SAFEBOOT.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.1, C4.1, C5.2, C6.1, I2C0.2, J2.2, J4.2, J8.3, PWR\0.2, U1.22 (V_BKCP), U1.23 (VCC), U1.7 (V_USB) and 2 more in the pin evidence |
| 10 | ANT_PWR | L1.2 |
| 9 | EXT_INT | U1.17 (EXT_INT) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, D1.2, D2.2, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND@3 (GND) and 16 more in the pin evidence |
| 6 | RXD1/PICO | J8.8, R6.2 |
| 1 | SCL/SCK | J2.4, J4.4, J8.9, R4.2, R7.1 |
| 2 | SDA/~{CS} | J2.3, J4.3, J8.6, R2.2, R8.1 |
| 5 | TXD1/POCI | J8.7, R3.2 |
| 8 | ~{RESET} | U1.8 (~{RESET}) |
| 7 | ~{SAFEBOOT} | U1.1 (~{SAFEBOOT}) |

## J5 · Second UART

GND to U1. Net-(J5-Pad3) to UNK3V3. RXD2 to J8. TXD2 to J8.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, D1.2, D2.2, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND@3 (GND) and 16 more in the pin evidence |
| 3 | Net-(J5-Pad3) | UNK3V3.1 |
| 4 | RXD2 | J8.4, R5.2 |
| 5 | TXD2 | J8.5, R11.2 |
| 2 | unconnected-(J5-Pad2) | — |
| 6 | unconnected-(J5-Pad6) | — |
