# Adafruit CAN Bus Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather CAN controller

SPI clock and data accompany CAN_CS_DEFAULT and CAN_INT_DEFAULT on the controller side.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C11.2, C14.1, IC1.5 (VIO), IC2.18 (VDD), JP1.15, R2.2, U1.3 (~{SHDN}), U1.5 (VIN) |
| 5 | A | JP1.12 |
| 3 | AREF | JP1.14 |
| 6 | B | JP1.11 |
| 7 | C | JP1.10 |
| 19 | CAN_CS_DEFAULT | JP2.10, SJ1.1 |
| 20 | CAN_INT_DEFAULT | JP2.9, SJ6.1 |
| 8 | D | JP1.9 |
| 9 | E | JP1.8 |
| 27 | EN | JP2.2 |
| 10 | F | JP1.7 |
| 16 | G | JP1.1 |
| 4 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C12.2, C14.2, C22.1, D1.3 and 10 more in the pin evidence |
| 21 | J | JP2.8 |
| 22 | K | JP2.7 |
| 23 | L | JP2.6 |
| 24 | M | JP2.5 |
| 13 | MISO | IC2.15 (SDO), JP1.4 |
| 12 | MOSI | IC2.14 (SDI), JP1.5 |
| 25 | N | JP2.4 |
| 1 | RESET | JP1.16, SJ5.1, SW1.B (S), SW1.B' (S1) |
| 14 | RX | JP1.3 |
| 11 | SCK | IC2.13 (SCK), JP1.6 |
| 18 | SCL | JP2.11 |
| 17 | SDA | JP2.12 |
| 15 | TX | JP1.2 |
| 26 | USB | JP2.3 |
| 28 | VBAT | JP2.1 |

## JP2 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | CAN_CS_DEFAULT | MS1.19 (GPIO5), SJ1.1 |
| 9 | CAN_INT_DEFAULT | MS1.20 (GPIO6), SJ6.1 |
| 2 | EN | MS1.27 (EN) |
| 8 | J | MS1.21 (GPIO9) |
| 7 | K | MS1.22 (GPIO10) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | MS1.18 (GPIOSCL) |
| 12 | SDA | MS1.17 (GPIOSDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP1 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C2.1, C11.2, C14.1, IC1.5 (VIO), IC2.18 (VDD), MS1.2 (3V), R2.2, U1.3 (~{SHDN}), U1.5 (VIN) |
| 12 | A | MS1.5 (GPIOA0) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C12.2, C14.2, C22.1, D1.3 and 10 more in the pin evidence |
| 4 | MISO | IC2.15 (SDO), MS1.13 (GPIOMISO) |
| 5 | MOSI | IC2.14 (SDI), MS1.12 (GPIOMOSI) |
| 16 | RESET | MS1.1 (~{RESET}), SJ5.1, SW1.B (S), SW1.B' (S1) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | IC2.13 (SCK), MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX) |

## JP4 · CAN control

CAN_CS, CAN_RESET and CAN_INT reach IC2. SILENT reaches IC1.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CAN_CS | IC2.16 (~{CS}), R2.1, SJ1.2 |
| 3 | CAN_RESET | IC2.17 (~{RESET}), SJ5.2 |
| 4 | SILENT | IC1.8 (S), R1.2 |
| 1 | ~{CAN_INT} | IC2.12 (~{INT}), SJ6.2 |
