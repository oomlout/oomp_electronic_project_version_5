# Adafruit Floppy Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather floppy drive I/O

Read and write data share the rows with step, direction, gate, select and drive status.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, IC1.3 (~{SHDN}), IC1.5 (VIN), JP3.15, R2.5 (2), R2.6 (2), R2.7 (2), R2.8 (2), R3.1, R3.2 (1), R3.3 (1) and 2 more in the pin evidence |
| 3 | AREF | JP3.14 |
| 6 | DENSITY_3V | JP3.11, R2.4 (1), U1.2 (A1) |
| 8 | DIR_3V | JP3.9, R2.1, U1.5 (A4) |
| 27 | EN | JP1.2 |
| 16 | G | JP3.1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, FDD1.1 (GND), FDD1.11 (GND), FDD1.13 (GND), FDD1.15 (GND), FDD1.17 (GND), FDD1.19 (GND), FDD1.21 (GND), FDD1.23 (GND) and 17 more in the pin evidence |
| 10 | INDEX_3V | JP3.7, U2.5 (A4) |
| 13 | MISO | JP3.4 |
| 12 | MOSI | JP3.5 |
| 7 | MOTOR_3V | JP3.10, R2.2 (1), U1.4 (A3) |
| 21 | RDDATA_3V | JP1.8, U2.8 (A7) |
| 19 | READY_3V | JP1.10, U2.9 (A8) |
| 1 | RESET | JP3.16 |
| 14 | RX | JP3.3 |
| 11 | SCK | JP3.6 |
| 18 | SCL | JP1.11 |
| 17 | SDA | JP1.12 |
| 5 | SELECT_3V | JP3.12, R2.3 (1), U1.3 (A2) |
| 20 | SIDE_3V | JP1.9, R3.6 (2), U1.8 (A7) |
| 9 | STEP_3V | JP3.8, R3.8 (2), U1.6 (A5) |
| 22 | TRACK0_3V | JP1.7, U2.6 (A5) |
| 15 | TX | JP3.2 |
| 26 | USB | JP1.3, X1.2 |
| 28 | VBAT | JP1.1 |
| 25 | WRDATA_3V | JP1.4, R3.7 (2), U1.7 (A6) |
| 24 | WRGATE_3V | JP1.5, SW1.B (P) |
| 23 | WRPROT_3V | JP1.6, U2.7 (A6) |

## JP1 · Floppy data row

Read, write, ready and track signals share the host row with SCL/SDA.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 8 | RDDATA_3V | MS1.21 (GPIO9), U2.8 (A7) |
| 10 | READY_3V | MS1.19 (GPIO5), U2.9 (A8) |
| 11 | SCL | MS1.18 (GPIOSCL) |
| 12 | SDA | MS1.17 (GPIOSDA) |
| 9 | SIDE_3V | MS1.20 (GPIO6), R3.6 (2), U1.8 (A7) |
| 7 | TRACK0_3V | MS1.22 (GPIO10), U2.6 (A5) |
| 3 | USB | MS1.26 (USB), X1.2 |
| 1 | VBAT | MS1.28 (VBAT) |
| 4 | WRDATA_3V | MS1.25 (GPIO13), R3.7 (2), U1.7 (A6) |
| 5 | WRGATE_3V | MS1.24 (GPIO12), SW1.B (P) |
| 6 | WRPROT_3V | MS1.23 (GPIO11), U2.7 (A6) |

## JP3 · Floppy control row

Motor, density, index and select share the host row with SPI and RX/TX.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C2.1, C4.1, IC1.3 (~{SHDN}), IC1.5 (VIN), MS1.2 (3V), R2.5 (2), R2.6 (2), R2.7 (2), R2.8 (2), R3.1, R3.2 (1), R3.3 (1) and 2 more in the pin evidence |
| 14 | AREF | MS1.3 (AREF) |
| 11 | DENSITY_3V | MS1.6 (GPIOA1), R2.4 (1), U1.2 (A1) |
| 9 | DIR_3V | MS1.8 (GPIOA3), R2.1, U1.5 (A4) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, FDD1.1 (GND), FDD1.11 (GND), FDD1.13 (GND), FDD1.15 (GND), FDD1.17 (GND), FDD1.19 (GND), FDD1.21 (GND), FDD1.23 (GND) and 17 more in the pin evidence |
| 7 | INDEX_3V | MS1.10 (GPIOA5), U2.5 (A4) |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 10 | MOTOR_3V | MS1.7 (GPIOA2), R2.2 (1), U1.4 (A3) |
| 16 | RESET | MS1.1 (~{RESET}) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 12 | SELECT_3V | MS1.5 (GPIOA0), R2.3 (1), U1.3 (A2) |
| 8 | STEP_3V | MS1.9 (GPIOA4), R3.8 (2), U1.6 (A5) |
| 2 | TX | MS1.15 (GPIOTX) |
