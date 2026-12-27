# Spark Fun GNSS Timing ZED F9 T · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Mode select I/O

RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C2.1, C7.2, C11.1, C12.2, D2.A, FENCE0.2, J1.4 (VCC), J2.2, J3.2 (VCC), J4.2, JP5.2, PWR0.2 and 5 more in the pin evidence |
| 8 | 5V | C13.1, D6.5, MEAS0.2, MEAS0.4 (2), U5.1 (IN), U5.3 (EN) |
| 9 | GND | B1.-, C1.2, C2.2, C7.1, C10.2, C11.2, C12.1, C13.2, D4.C, D5.C, D6.2, D7.C and 79 more in the pin evidence |
| 3 | RXI/COPI | R2.P6 (2) |
| 5 | RXI2 | J1.3 (TXO), R4.P7 (2) |
| 1 | SCL/SCK | J2.4, J3.4 (SCL), J4.4, R2.P8 (2), R19.1 |
| 4 | SDA/!CS | J2.3, J3.3 (SDA), J4.3, R2.P7 (2), R20.1 |
| 2 | TXO/CIPO | R2.P5 (2) |
| 6 | TXO2 | J1.2 (RXI), R4.P8 (2) |

## J3 · Shared I2C

SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C7.2, C11.1, C12.2, D2.A, FENCE0.2, J1.4 (VCC), J2.2, J4.2, J7.7, JP5.2, PWR0.2 and 5 more in the pin evidence |
| 1 | GND | B1.-, C1.2, C2.2, C7.1, C10.2, C11.2, C12.1, C13.2, D4.C, D5.C, D6.2, D7.C and 79 more in the pin evidence |
| 4 | SCL/SCK | J2.4, J4.4, J7.1, R2.P8 (2), R19.1 |
| 3 | SDA/!CS | J2.3, J4.3, J7.4, R2.P7 (2), R20.1 |

## J8 · Mode and ready

D_SEL to R3. TX_READY to R3.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D_SEL | R3.P6 (2) |
| 2 | TX_READY | R3.P5 (2) |

## J6 · Timing and control

EXTINT to R9. FENCE_STAT to D8. PPS1_STAT to PPS1. PPS2_STAT to PPS2. ~{RESET} to R3. ~{SAFE} to R3.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | EXTINT | R9.P5 (2) |
| 1 | FENCE_STAT | D8.C, R9.P8 (2) |
| 3 | PPS1_STAT | PPS1.2, R9.P6 (2) |
| 2 | PPS2_STAT | PPS2.2, R9.P7 (2) |
| 6 | !RESET! | R3.P7 (2) |
| 5 | !SAFE! | R3.P8 (2) |

## J1 · Second UART

3.3V to U3. GND to U3. RXI2 to J7. TXO2 to J7.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C7.2, C11.1, C12.2, D2.A, FENCE0.2, J2.2, J3.2 (VCC), J4.2, J7.7, JP5.2, PWR0.2 and 5 more in the pin evidence |
| 6 | GND | B1.-, C1.2, C2.2, C7.1, C10.2, C11.2, C12.1, C13.2, D4.C, D5.C, D6.2, D7.C and 79 more in the pin evidence |
| 3 | RXI2 | J7.5, R4.P7 (2) |
| 2 | TXO2 | J7.6, R4.P8 (2) |
| 5 | unconnected-(J1-CTS-Pad5) | — |
| 1 | unconnected-(J1-DTR-Pad1) | — |
