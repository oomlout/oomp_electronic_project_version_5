# Spark Fun Digi XBee Development Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J10 · Enable contact

EN to U2.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | R3.1, U2.2 (EN) |

## J9 · VIN contact

VIN to U4.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | C8.1, D1.C, D5.C, D6.A, Q2.1 (G), R4.1, R20.2, U4.4 (VIN) |

## J12 · Battery leads

GND to ALED0. V_BATT to U4.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 36 more in the pin evidence |
| 2 | V_BATT | C15.1, J8.2 (+), Q2.3 (D), U4.3 (VBAT) |

## J5 · Radio control

SCL without SDA. SPI clock, select and PICO are here. POCI is on J6. Check RTS, CTS and sleep.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | J2.20 (DIO0/AD0), S2.1, S2.2 |
| 2 | D1/SCL | J2.19 (SCL/DIO1/AD1), J4.4, R15.1 |
| 3 | D2/SPI_CLK | J2.18 (ATTN/CLK/~{RTS2}/DIO2/AD2) |
| 4 | D3/SPI_~{CS} | J2.17 (~{CS}/~{CTS2}/DIO3/AD3) |
| 10 | D4/SPI_PICO | J2.11 (PICO/TX2/DIO4), R9.1 |
| 6 | D5/ASSOCIATE | J2.15 (ASSOCIATE/DIO5), R12.1 |
| 5 | D6/~{RTS} | J2.16 (~{RTS}/DIO6), U7.2 (~{RTS}) |
| 9 | D7/~{CTS} | J2.12 (~{CTS}/DIO7), U7.9 (~{CTS}) |
| 8 | D9/~{SLEEP} | J2.13 (~{SLEEP}/DIO9) |
| 7 | unconnected-(J5-Pad7) | — |

## J6 · Radio serial

D13/TXO and D14/RXI reach J2. POCI alone is not SPI. SDA is absent.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, C7.1, C9.1, C10.1, C11.1, C12.1, C13.1, I2C_PU0.2, J2.1 (VCC), J4.2, L1.P$2 (2) and 4 more in the pin evidence |
| 9 | D8/~{DTR} | J2.9 (DTR/DIO8), U7.1 (~{DTR}) |
| 6 | D10/RSSI_PWM | J2.6 (VUSB/RSSI/DIO10), R2.1 |
| 7 | D11/SDA | J4.3, R14.1, U6.7 (D1+) |
| 4 | D12/SPI_POCI | J2.4 (POCI/DIO12) |
| 2 | D13/TXO | J2.2 (DOUT), U7.4 (RXD) |
| 3 | D14/RXI | J2.3 (DIN/~{CONFIG}), U7.20 (TXD) |
| 10 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 36 more in the pin evidence |
| 8 | unconnected-(J6-Pad8) | — |
| 5 | ~{RESET} | C6.1, J2.5 (~{RESET}), S1.1, S1.2 |

## J2 · XBee socket

D1 supplies SCL. D2 to D4 and D12 carry SPI. D13 and D14 carry UART. D+ shares SDA.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, C7.1, C9.1, C10.1, C11.1, C12.1, C13.1, I2C_PU0.2, J4.2, J6.1, L1.P$2 (2) and 4 more in the pin evidence |
| 20 | D0 | J5.1, S2.1, S2.2 |
| 19 | D1/SCL | J4.4, J5.2, R15.1 |
| 18 | D2/SPI_CLK | J5.3 |
| 17 | D3/SPI_~{CS} | J5.4 |
| 11 | D4/SPI_PICO | J5.10, R9.1 |
| 15 | D5/ASSOCIATE | J5.6, R12.1 |
| 16 | D6/~{RTS} | J5.5, U7.2 (~{RTS}) |
| 12 | D7/~{CTS} | J5.9, U7.9 (~{CTS}) |
| 9 | D8/~{DTR} | J6.9, U7.1 (~{DTR}) |
| 13 | D9/~{SLEEP} | J5.8 |
| 6 | D10/RSSI_PWM | J6.6, R2.1 |
| 4 | D12/SPI_POCI | J6.4 |
| 2 | D13/TXO | J6.2, U7.4 (RXD) |
| 3 | D14/RXI | J6.3, U7.20 (TXD) |
| 10 | GND | ALED0.1, C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 36 more in the pin evidence |
| 7 | XBEE_D+/SDA | U6.3 (D+) |
| 8 | XBEE_D- | U6.4 (D-) |
| 5 | ~{RESET} | C6.1, J6.5, S1.1, S1.2 |
