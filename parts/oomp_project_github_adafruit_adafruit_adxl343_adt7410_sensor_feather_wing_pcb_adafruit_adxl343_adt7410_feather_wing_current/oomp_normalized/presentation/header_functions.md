# Adafruit ADXL343 ADT7410 Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(MS1-EN) | MS1.27 (EN) |
| 10 | Net-(MS1-GPIO5) | MS1.19 (GPIO5) |
| 9 | Net-(MS1-GPIO6) | MS1.20 (GPIO6) |
| 8 | Net-(MS1-GPIO9) | MS1.21 (GPIO9) |
| 7 | Net-(MS1-GPIO10) | MS1.22 (GPIO10) |
| 6 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 11 | SCL | CONN1.4 (SCL), MS1.18 (GPIOSCL), R3.1, U1.1 (SCL), U2.14 (SCL) |
| 12 | SDA | CONN1.3 (SDA), MS1.17 (GPIOSDA), R1.5 (2), U1.2 (SDA), U2.13 (SDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## MS1 · Feather sensor bus

SCL and SDA carry sensor traffic alongside the 3.3 V rail and ground.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, C4.1, CONN1.2 (V+), JP3.15, R1.4 (1), R1.7 (2), R1.8 (2), R2.1, R2.2 (1), R3.2 and 7 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP3.13, R1.3 (1), R2.3 (1), R2.5 (2), U1.7 (GND) and 3 more in the pin evidence |
| 3 | Net-(MS1-AREF) | JP3.14 |
| 27 | Net-(MS1-EN) | JP2.2 |
| 19 | Net-(MS1-GPIO5) | JP2.10 |
| 20 | Net-(MS1-GPIO6) | JP2.9 |
| 21 | Net-(MS1-GPIO9) | JP2.8 |
| 22 | Net-(MS1-GPIO10) | JP2.7 |
| 23 | Net-(MS1-GPIO11) | JP2.6 |
| 24 | Net-(MS1-GPIO12) | JP2.5 |
| 25 | Net-(MS1-GPIO13) | JP2.4 |
| 5 | Net-(MS1-GPIOA0) | JP3.12 |
| 6 | Net-(MS1-GPIOA1) | JP3.11 |
| 7 | Net-(MS1-GPIOA2) | JP3.10 |
| 8 | Net-(MS1-GPIOA3) | JP3.9 |
| 9 | Net-(MS1-GPIOA4) | JP3.8 |
| 10 | Net-(MS1-GPIOA5) | JP3.7 |
| 13 | Net-(MS1-GPIOMISO) | JP3.4 |
| 12 | Net-(MS1-GPIOMOSI) | JP3.5 |
| 14 | Net-(MS1-GPIORX) | JP3.3 |
| 11 | Net-(MS1-GPIOSCK) | JP3.6 |
| 15 | Net-(MS1-GPIOTX) | JP3.2 |
| 16 | Net-(MS1-NC) | JP3.1 |
| 1 | Net-(MS1-~{RESET}) | JP3.16 |
| 18 | SCL | CONN1.4 (SCL), JP2.11, R3.1, U1.1 (SCL), U2.14 (SCL) |
| 17 | SDA | CONN1.3 (SDA), JP2.12, R1.5 (2), U1.2 (SDA), U2.13 (SDA) |
| 26 | USB | JP2.3 |
| 28 | VBAT | JP2.1 |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, C3.1, C4.1, CONN1.2 (V+), MS1.2 (3V), R1.4 (1), R1.7 (2), R1.8 (2), R2.1, R2.2 (1), R3.2 and 7 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), MS1.4 (GND), R1.3 (1), R2.3 (1), R2.5 (2), U1.7 (GND) and 3 more in the pin evidence |
| 14 | Net-(MS1-AREF) | MS1.3 (AREF) |
| 12 | Net-(MS1-GPIOA0) | MS1.5 (GPIOA0) |
| 11 | Net-(MS1-GPIOA1) | MS1.6 (GPIOA1) |
| 10 | Net-(MS1-GPIOA2) | MS1.7 (GPIOA2) |
| 9 | Net-(MS1-GPIOA3) | MS1.8 (GPIOA3) |
| 8 | Net-(MS1-GPIOA4) | MS1.9 (GPIOA4) |
| 7 | Net-(MS1-GPIOA5) | MS1.10 (GPIOA5) |
| 4 | Net-(MS1-GPIOMISO) | MS1.13 (GPIOMISO) |
| 5 | Net-(MS1-GPIOMOSI) | MS1.12 (GPIOMOSI) |
| 3 | Net-(MS1-GPIORX) | MS1.14 (GPIORX) |
| 6 | Net-(MS1-GPIOSCK) | MS1.11 (GPIOSCK) |
| 2 | Net-(MS1-GPIOTX) | MS1.15 (GPIOTX) |
| 1 | Net-(MS1-NC) | MS1.16 (NC) |
| 16 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}) |

## JP1 · Control contacts

CT and INT reach U1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CT | R1.2 (1), U1.6 (CT) |
| 2 | INT | R1.1, U1.5 (INT) |

## JP4 · Control contacts

INT1 and INT2 reach U2.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | R2.8 (2), U2.8 (INT1) |
| 2 | INT2 | R2.7 (2), U2.9 (INT2) |
