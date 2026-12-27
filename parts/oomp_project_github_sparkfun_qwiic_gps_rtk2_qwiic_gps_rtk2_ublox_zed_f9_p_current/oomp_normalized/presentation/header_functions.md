# Qwiic GPS RTK2 ublox ZED-F9P · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Mode select I/O

RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C2.1, C4.1, C5.2, C7.2, D2.A, J1.4 (VCC), J2.2, J3.2 (VCC), J4.2, JP5.2, PWR0.2, R15.2 and 4 more in the pin evidence |
| 8 | 5V | C6.1, D6.5, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), U2.1 (IN), U2.3 (EN) |
| 9 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, D1.C, D3.C, D4.C, D6.2 and 80 more in the pin evidence |
| 5 | RX2 | J1.3 (TXO), R22.2 |
| 3 | RXI/MOSI | R6.2 |
| 1 | SCL/SCK | J2.4, J3.4 (SCL), J4.4, R4.2, R7.1 |
| 4 | SDA/~{CS} | J2.3, J3.3 (SDA), J4.3, R2.2, R8.1 |
| 6 | TX2 | J1.2 (RXI), R23.2 |
| 2 | TXO/MISO | R3.2 |

## J3 · Shared I2C

SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, C5.2, C7.2, D2.A, J1.4 (VCC), J2.2, J4.2, J7.7, JP5.2, PWR0.2, R15.2 and 4 more in the pin evidence |
| 1 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, D1.C, D3.C, D4.C, D6.2 and 80 more in the pin evidence |
| 4 | SCL/SCK | J2.4, J4.4, J7.1, R4.2, R7.1 |
| 3 | SDA/~{CS} | J2.3, J4.3, J7.4, R2.2, R8.1 |

## J6 · Timing and control

FENCE_STAT to FENCE0. INT to R18. PPS_STAT to PPS_LED0. RTK_STAT to R24. ~{RESET} to R19. ~{SAFE} to R20.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | FENCE_STAT | FENCE0.2, R25.2 |
| 6 | INT | R18.2 |
| 3 | PPS_STAT | PPS_LED0.2, R21.2 |
| 2 | RTK_STAT | R24.2, RTK0.2 |
| 4 | ~{RESET} | R19.2 |
| 5 | ~{SAFE} | R20.2 |

## J1 · Second UART

3.3V to U2. GND to U2. RX2 to J7. TX2 to J7.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C4.1, C5.2, C7.2, D2.A, J2.2, J3.2 (VCC), J4.2, J7.7, JP5.2, PWR0.2, R15.2 and 4 more in the pin evidence |
| 6 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, D1.C, D3.C, D4.C, D6.2 and 80 more in the pin evidence |
| 3 | RX2 | J7.5, R22.2 |
| 2 | TX2 | J7.6, R23.2 |
| 5 | unconnected-(J1-CTS-Pad5) | — |
| 1 | unconnected-(J1-DTR-Pad1) | — |
