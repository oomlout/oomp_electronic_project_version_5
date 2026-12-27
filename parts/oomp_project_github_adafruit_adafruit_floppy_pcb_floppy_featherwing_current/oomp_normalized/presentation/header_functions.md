# floppy featherwing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Disk signals

CHANGE, SIDE, READDATA, PROT, TRACK0, WRITEGATE and WRITEDATA share FDD1. I²C passes through.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | CHANGE | FDD1.34 (READY), MS1.19 (GPIO5) |
| 2 | EN | MS1.27 (EN) |
| 7 | PROT | FDD1.28 (WRITE_PROT), MS1.22 (GPIO10) |
| 8 | READDATA | FDD1.30 (READ_DATA), MS1.21 (GPIO9), R1.1 |
| 11 | SCL | MS1.18 (GPIOSCL) |
| 12 | SDA | MS1.17 (GPIOSDA) |
| 9 | SIDE | FDD1.32 (SIDE_SELECT), MS1.20 (GPIO6) |
| 6 | TRACK0 | FDD1.26 (TRACK00), MS1.23 (GPIO11) |
| 3 | USB | MS1.26 (USB), X1.2 |
| 1 | VBAT | MS1.28 (VBAT) |
| 4 | WRITEDATA | FDD1.22 (WRITE_DATA), MS1.25 (GPIO13) |
| 5 | WRITEGATE | FDD1.24 (WRITE_GATE), MS1.24 (GPIO12) |

## JP3 · Disk controls

A0 to A5 carry DENSITY, INDEX, SELECT, ENABLE, DIRECTION and STEP. SPI and UART pass through.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | MS1.2 (3V), R1.2 |
| 14 | AREF | MS1.3 (AREF) |
| 12 | DENSITY | FDD1.2 (DENSITY), MS1.5 (GPIOA0) |
| 8 | DIRECTION | FDD1.18 (DIRECTION), MS1.9 (GPIOA4) |
| 9 | ENABLE | FDD1.16 (MOTOR_ON), MS1.8 (GPIOA3) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | FDD1.1 (GND), FDD1.11 (GND), FDD1.13 (GND), FDD1.15 (GND), FDD1.17 (GND), FDD1.19 (GND), FDD1.21 (GND), FDD1.23 (GND), FDD1.25 (GND), FDD1.27 (GND), FDD1.29 (GND), FDD1.3 (GND) and 7 more in the pin evidence |
| 11 | INDEX | FDD1.6 (SELECT3), MS1.6 (GPIOA1) |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 16 | RESET | MS1.1 (~{RESET}) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 10 | SELECT | FDD1.12 (SELECT1), MS1.7 (GPIOA2) |
| 7 | STEP | FDD1.20 (STEP), MS1.10 (GPIOA5) |
| 2 | TX | MS1.15 (GPIOTX) |

## MS1 · Feather host

Host GPIO and analog rows carry floppy signals. SPI, I²C and serial contacts pass to JP1 and JP3.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP3.15, R1.2 |
| 3 | AREF | JP3.14 |
| 19 | CHANGE | FDD1.34 (READY), JP1.10 |
| 5 | DENSITY | FDD1.2 (DENSITY), JP3.12 |
| 9 | DIRECTION | FDD1.18 (DIRECTION), JP3.8 |
| 27 | EN | JP1.2 |
| 8 | ENABLE | FDD1.16 (MOTOR_ON), JP3.9 |
| 16 | G | JP3.1 |
| 4 | GND | FDD1.1 (GND), FDD1.11 (GND), FDD1.13 (GND), FDD1.15 (GND), FDD1.17 (GND), FDD1.19 (GND), FDD1.21 (GND), FDD1.23 (GND), FDD1.25 (GND), FDD1.27 (GND), FDD1.29 (GND), FDD1.3 (GND) and 7 more in the pin evidence |
| 6 | INDEX | FDD1.6 (SELECT3), JP3.11 |
| 13 | MISO | JP3.4 |
| 12 | MOSI | JP3.5 |
| 22 | PROT | FDD1.28 (WRITE_PROT), JP1.7 |
| 21 | READDATA | FDD1.30 (READ_DATA), JP1.8, R1.1 |
| 1 | RESET | JP3.16 |
| 14 | RX | JP3.3 |
| 11 | SCK | JP3.6 |
| 18 | SCL | JP1.11 |
| 17 | SDA | JP1.12 |
| 7 | SELECT | FDD1.12 (SELECT1), JP3.10 |
| 20 | SIDE | FDD1.32 (SIDE_SELECT), JP1.9 |
| 10 | STEP | FDD1.20 (STEP), JP3.7 |
| 23 | TRACK0 | FDD1.26 (TRACK00), JP1.6 |
| 15 | TX | JP3.2 |
| 26 | USB | JP1.3, X1.2 |
| 28 | VBAT | JP1.1 |
| 25 | WRITEDATA | FDD1.22 (WRITE_DATA), JP1.4 |
| 24 | WRITEGATE | FDD1.24 (WRITE_GATE), JP1.5 |

## FDD1 · Disk IDC

Read, write and control run directly to MS1. READY uses CHANGE. R1 biases READDATA.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/floppy`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 34 | CHANGE | JP1.10, MS1.19 (GPIO5) |
| 2 | DENSITY | JP3.12, MS1.5 (GPIOA0) |
| 18 | DIRECTION | JP3.8, MS1.9 (GPIOA4) |
| 16 | ENABLE | JP3.9, MS1.8 (GPIOA3) |
| 1 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 11 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 13 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 15 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 17 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 19 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 21 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 23 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 25 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 27 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 29 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 3 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 31 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 33 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 5 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 7 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 9 | GND | JP3.13, MS1.4 (GND), X1.1 |
| 6 | INDEX | JP3.11, MS1.6 (GPIOA1) |
| 28 | PROT | JP1.7, MS1.22 (GPIO10) |
| 30 | READDATA | JP1.8, MS1.21 (GPIO9), R1.1 |
| 12 | SELECT | JP3.10, MS1.7 (GPIOA2) |
| 32 | SIDE | JP1.9, MS1.20 (GPIO6) |
| 20 | STEP | JP3.7, MS1.10 (GPIOA5) |
| 26 | TRACK0 | JP1.6, MS1.23 (GPIO11) |
| 22 | WRITEDATA | JP1.4, MS1.25 (GPIO13) |
| 24 | WRITEGATE | JP1.5, MS1.24 (GPIO12) |
| 8 | unconnected-(FDD1-INDEX-Pad8) | — |
| 4 | unconnected-(FDD1-IN_USE-Pad4) | — |
| 10 | unconnected-(FDD1-SELECT0-Pad10) | — |
| 14 | unconnected-(FDD1-SELECT2-Pad14) | — |
