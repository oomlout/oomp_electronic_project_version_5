# Spark Fun GPS NEO M9 N SMA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Shared I2C

SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.2, D2.A, J1.3, J2.2, J4.2, JP5.2, PWR\0.2, R15.2, R16.2, U1.23 (VCC), U1.7 (VDD_USB) and 1 more in the pin evidence |
| 1 | GND | B1.-, C1.2, C3.2, C4.2, C5.1, C6.2, D3.2, E1.GND@0 (GND), E1.GND@1 (GND), J1.1, J2.1, J3.GND and 13 more in the pin evidence |
| 4 | SCL/SCK | J1.7, J2.4, J4.4, R4.2, R7.1 |
| 3 | SDA/~{CS} | J1.4, J2.3, J4.3, R2.2, R8.1 |

## J1 · Mode select I/O

RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, C5.2, D2.A, J2.2, J4.2, J5.2, JP5.2, PWR\0.2, R15.2, R16.2, U1.23 (VCC), U1.7 (VDD_USB) and 1 more in the pin evidence |
| 2 | 5V | C6.1, D3.5, J3.VBUS1 (VBUS), J3.VBUS2 (VBUS), U2.1 (IN), U2.3 (EN) |
| 1 | GND | B1.-, C1.2, C3.2, C4.2, C5.1, C6.2, D3.2, E1.GND@0 (GND), E1.GND@1 (GND), J2.1, J3.GND, J3.GND2 (GND) and 13 more in the pin evidence |
| 5 | RXI/SDI | R6.2 |
| 7 | SCL/SCK | J2.4, J4.4, J5.4, R4.2, R7.1 |
| 4 | SDA/~{CS} | J2.3, J4.3, J5.3, R2.2, R8.1 |
| 6 | TXO/SDO | R3.2 |

## JP15 · Timing and control

INT to U1. PPS to U1. ~{RESET} to U1. ~{SAFE} to U1.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U1.4 (EXT_INT) |
| 4 | PPS | PPS0.2, U1.3 (TIMEPULSE) |
| 3 | ~{RESET} | U1.8 (~{RST}) |
| 2 | ~{SAFE} | U1.1 (~{SAFEBOOT}) |
