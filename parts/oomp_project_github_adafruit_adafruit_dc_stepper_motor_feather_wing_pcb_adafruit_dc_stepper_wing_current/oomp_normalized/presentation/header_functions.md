# Adafruit DC+Stepper Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather motor control

SCL and SDA address U2. VCC and ground accompany the control pair.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C2.2, C4.-, C5.-, C6.2, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1'), IC1.9 (PGND2), IC3.10 (PGND2'), IC3.18 (GND) and 17 more in the pin evidence |
| 3 | Net-(MS1-AREF) | JP2.14 |
| 27 | Net-(MS1-EN) | JP1.2 |
| 19 | Net-(MS1-GPIO5) | JP1.10 |
| 20 | Net-(MS1-GPIO6) | JP1.9 |
| 21 | Net-(MS1-GPIO9) | JP1.8 |
| 22 | Net-(MS1-GPIO10) | JP1.7 |
| 23 | Net-(MS1-GPIO11) | JP1.6 |
| 24 | Net-(MS1-GPIO12) | JP1.5 |
| 25 | Net-(MS1-GPIO13) | JP1.4 |
| 5 | Net-(MS1-GPIOA0) | JP2.12 |
| 6 | Net-(MS1-GPIOA1) | JP2.11 |
| 7 | Net-(MS1-GPIOA2) | JP2.10 |
| 8 | Net-(MS1-GPIOA3) | JP2.9 |
| 9 | Net-(MS1-GPIOA4) | JP2.8 |
| 10 | Net-(MS1-GPIOA5) | JP2.7 |
| 13 | Net-(MS1-GPIOMISO) | JP2.4 |
| 12 | Net-(MS1-GPIOMOSI) | JP2.5 |
| 14 | Net-(MS1-GPIORX) | JP2.3 |
| 11 | Net-(MS1-GPIOSCK) | JP2.6 |
| 15 | Net-(MS1-GPIOTX) | JP2.2 |
| 16 | Net-(MS1-NC) | JP2.1 |
| 26 | Net-(MS1-USB) | JP1.3 |
| 28 | Net-(MS1-VBAT) | JP1.1 |
| 1 | Net-(MS1-~{RESET}) | JP2.16, SW1.B (S), SW1.B' (S1) |
| 18 | SCL | JP1.11, R10.2 (1), U2.26 (SCL) |
| 17 | SDA | JP1.12, R10.1, U2.27 (SDA) |
| 2 | VCC | A0.1, A1.1, A2.1, A3.2, A4.2, C2.1, C6.1, C10.1, IC1.19 (STBY), IC1.20 (VCC), IC3.19 (STBY), IC3.20 (VCC) and 5 more in the pin evidence |

## JP1 · I²C access

SCL and SDA reach U2 and R10.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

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
| 3 | Net-(MS1-USB) | MS1.26 (USB) |
| 1 | Net-(MS1-VBAT) | MS1.28 (VBAT) |
| 11 | SCL | MS1.18 (GPIOSCL), R10.2 (1), U2.26 (SCL) |
| 12 | SDA | MS1.17 (GPIOSDA), R10.1, U2.27 (SDA) |

## JP2 · Feather signal row

SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | C2.2, C4.-, C5.-, C6.2, C10.2, IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1), IC1.4 (PGND1'), IC1.9 (PGND2), IC3.10 (PGND2'), IC3.18 (GND) and 17 more in the pin evidence |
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
| 16 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
| 15 | VCC | A0.1, A1.1, A2.1, A3.2, A4.2, C2.1, C6.1, C10.1, IC1.19 (STBY), IC1.20 (VCC), IC3.19 (STBY), IC3.20 (VCC) and 5 more in the pin evidence |
