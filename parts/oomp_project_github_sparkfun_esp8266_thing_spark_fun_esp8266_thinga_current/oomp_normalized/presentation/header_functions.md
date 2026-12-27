# Spark Fun ESP8266 Thinga · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · I2C expansion

GPIO2/SDA and GPIO14/SCL reach U1 and optional U5 to U7. Check pull-up links.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C9.2, C10.2, C11.2, C12.2, E1.GND, E1.GND2 (GND) and 29 more in the pin evidence |
| 3 | GPIO2/SDA | R11.1, U1.14 (GPIO2), U5.5 (SDA), U6.6 (SDA), U7.6 (SDA) |
| 4 | GPIO14/SCL | R13.1, U1.9 (MTMS/SPICLK/GPIO14), U5.6 (SCL), U6.1 (SCL), U7.4 (SCL) |
| 2 | VCC | C1.1, C2.1, C9.1, C10.1, C11.1, C12.1, D4.A, R3.2, R6.2, R15.2, SJ2.2, SJ4.2 and 12 more in the pin evidence |

## JP3 · ESP8266 I/O

ADC to U1. CHIP_EN to U1. GND to U1. GPIO0 to U1. GPIO4 to U1. GPIO5 to U1. GPIO12 to U1. GPIO13 to U1. GPIO16 to U1. VIN to U4.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADC | U1.6 (TOUT/ADC) |
| 10 | CHIP_EN | R3.1, U1.7 (CHIP_EN) |
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C9.2, C10.2, C11.2, C12.2, E1.GND, E1.GND2 (GND) and 29 more in the pin evidence |
| 4 | GPIO0 | D5.A, R15.1, U1.15 (SPICS2/GPIO0) |
| 5 | GPIO4 | U1.16 (GPIO4) |
| 3 | GPIO5 | D2.A, U1.24 (GPIO5) |
| 7 | GPIO12 | U1.10 (MTDI/SPIQ/GPIO12) |
| 6 | GPIO13 | U1.12 (MTCK/SPID/GPIO13) |
| 8 | GPIO16 | U1.8 (XPD_DCDC/GPIO16) |
| 2 | VIN | C7.1, D3.C, Q1.2 (S), S1.3 (S), U4.1 (IN) |

## JP4 · FTDI serial

U0RXI and U0TXO reach U1. Check DTR reset coupling and FTDI_VCC.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| DTR | DTR | C6.2, SJ1.2, SJ3.1 |
| VCC | FTDI_VCC | SJ4.1 |
| GND | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C7.2, C9.2, C10.2, C11.2, C12.2, E1.GND, E1.GND2 (GND) and 29 more in the pin evidence |
| TXO | U0RXI | U1.25 (U0RXD) |
| RXI | U0TXO | U1.26 (U0TXD) |
| CTS | unconnected-(JP4-5-PadCTS) | — |
