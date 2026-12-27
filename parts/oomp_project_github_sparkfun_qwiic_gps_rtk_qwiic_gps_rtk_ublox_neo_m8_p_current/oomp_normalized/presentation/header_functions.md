# Qwiic GPS RTK ublox NEO M8 P · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Mode select I/O

RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, C5.2, D2.A, J2.2, J3.2 (VCC), J4.2, JP5.2, R1.2, R15.2, U1.23 (VCC), U1.7 (VDD_USB), U2.5 (OUT) |
| 2 | 5V | C6.1, D5.5, J6.VBUS, U2.1 (IN), U2.3 (EN) |
| 1 | GND | B1.-, C1.2, C3.2, C4.2, C5.1, C6.2, D1.C, D3.C, D4.C, D5.2, J2.1, J3.1 (GND) and 12 more in the pin evidence |
| 5 | RXI/MOSI | R6.2 |
| 7 | SCL/SCK | J2.4, J3.4 (SCL), J4.4, R4.2, R7.1 |
| 4 | SDA/~{CS} | J2.3, J3.3 (SDA), J4.3, R2.2, R8.1 |
| 6 | TXO/MISO | R3.2 |

## J3 · Shared I2C

SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.2, D2.A, J1.3, J2.2, J4.2, JP5.2, R1.2, R15.2, U1.23 (VCC), U1.7 (VDD_USB), U2.5 (OUT) |
| 1 | GND | B1.-, C1.2, C3.2, C4.2, C5.1, C6.2, D1.C, D3.C, D4.C, D5.2, J1.1, J2.1 and 12 more in the pin evidence |
| 4 | SCL/SCK | J1.7, J2.4, J4.4, R4.2, R7.1 |
| 3 | SDA/~{CS} | J1.4, J2.3, J4.3, R2.2, R8.1 |

## JP15 · Timing and control

FENCE_STAT to U1. INT to U1. PPS to U1. RTK_STAT to U1. ~{RESET} to U1. ~{SAFE} to U1.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | FENCE_STAT | JP3.2, U1.16 (GEO_STAT) |
| 1 | INT | U1.4 (INT) |
| 4 | PPS | JP1.2, U1.3 (TIMEPULSE) |
| 5 | RTK_STAT | JP2.2, U1.15 (RTK_STAT) |
| 3 | ~{RESET} | U1.8 (~{RST}) |
| 2 | ~{SAFE} | U1.1 (~{SAFEBOOT}) |
