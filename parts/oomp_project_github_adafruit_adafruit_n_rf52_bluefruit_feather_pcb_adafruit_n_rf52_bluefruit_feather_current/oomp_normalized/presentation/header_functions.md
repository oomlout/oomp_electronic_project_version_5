# Adafruit n RF52 Bluefruit Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather expansion

U1 exposes analog channels and digital I/O with SPI, I²C, serial, DFU and reset lines.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C8.1, C10.1, D4.C, R7.2, U1.11 (VDD), U2.5 (OUT), U4.5 (VIO), U4.6 (VDD), U4.7 (REGIN), X1.1 (VCC) |
| 3 | 3.3V | C3.1, C8.1, C10.1, D4.C, R7.2, U1.11 (VDD), U2.5 (OUT), U4.5 (VIO), U4.6 (VDD), U4.7 (REGIN), X1.1 (VCC) |
| 5 | A0/0.02 | U1.15 (P0.02/AIN0) |
| 6 | A1/0.03 | U1.16 (P0.03/AIN1) |
| 7 | A2/0.04 | U1.17 (P0.04/AIN2) |
| 8 | A3/0.05 | U1.18 (P0.05/AIN3) |
| 9 | A4/0.28 | U1.5 (P0.28/AIN4) |
| 10 | A5/0.29 | U1.6 (P0.29/AIN5) |
| 20 | A6/P0.30 | U1.7 (P0.30/AIN6) |
| 21 | A7/P0.31 | C12.1, R4.2, R6.1, U1.8 (P0.31/AIN7) |
| 16 | DFU | SW2.B (S), SW2.B' (S1), U1.34 (P0.20) |
| 27 | EN | R5.1, U2.3 (EN) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, C13.2 and 29 more in the pin evidence |
| 13 | MISO | U1.28 (P0.14) |
| 12 | MOSI | U1.27 (P0.13) |
| 23 | P0.07 | U1.20 (P0.07) |
| 22 | P0.11 | U1.25 (P0.11) |
| 24 | P0.15 | U1.29 (P0.15) |
| 25 | P0.16 | U1.30 (P0.16) |
| 19 | P0.27 | U1.4 (P0.27) |
| 1 | RESET | D4.A, R7.1, SJ2.1, SW1.A (P), SW1.A' (P1), U1.35 (P0.21/RESET), X1.10 (NRESET) |
| 14 | RXD | R9.2, U1.21 (P0.08) |
| 11 | SCK | U1.26 (P0.12) |
| 18 | SCL | U1.3 (P0.26) |
| 17 | SDA | U1.2 (P0.25) |
| 15 | TXD | U1.19 (P0.06), U4.20 (RXD) |
| 28 | VBAT | C5.1, Q3.3 (D), R4.1, U3.3 (VBAT), X2.2 |
| 26 | VBUS | CHG0.A, D5.A, Q3.1 (G), R12.2, U3.4 (VDD), U4.8 (VBUS), X3.VBUS |

## X1 · SWD programming

SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C8.1, C10.1, D4.C, MS1.2 (3V), MS1.3 (AREF), R7.2, U1.11 (VDD), U2.5 (OUT), U4.5 (VIO), U4.6 (VDD), U4.7 (REGIN) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, C13.2 and 26 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, C13.2 and 26 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, C13.2 and 26 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, C13.2 and 26 more in the pin evidence |
| 10 | RESET | D4.A, MS1.1 (~{RESET}), R7.1, SJ2.1, SW1.A (P), SW1.A' (P1), U1.35 (P0.21/RESET) |
| 4 | SWCLK | TP4.P$1, U1.36 (SWDCLK) |
| 2 | SWDIO | TP3.P$1, U1.37 (SWDIO) |
| 6 | SWO | U1.32 (P0.18/SWO) |
| 8 | unconnected-(X1-TDI-Pad8) | — |

## JP1 · NFC contact

P0.10/NFC2 goes to U1. Check the antenna configuration.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | P0.10/NFC2 | C9.1, U1.23 (P0.10) |

## JP2 · NFC contact

P0.09/NFC1 goes to U1. Check the antenna configuration.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | P0.09/NFC1 | C13.1, U1.22 (P0.09) |
