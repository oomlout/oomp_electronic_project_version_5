# Adafruit n RF52840 Bluefruit Feather Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · I2C, SPI, UART and I/O

Access SDA/SCL, MOSI/MISO/SCK and RXD/TXD beside A0 to A5, digital pins, reset, enable and the supply rails.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.2, C4.2, C5.2, C8.2, IC2.8 (VCC), L1.1, MDBT1.28 (VDD), MDBT1.30 (VDDH), U2.5 (OUT), X2.1 (VCC) |
| 5 | A0 | MDBT1.20 (P0.04/AIN2) |
| 6 | A1 | MDBT1.21 (P0.05/AIN3) |
| 7 | A2 | MDBT1.14 (P0.30/AIN6) |
| 8 | A3 | MDBT1.13 (P0.28/AIN4) |
| 9 | A4 | MDBT1.11 (P0.02/AIN0) |
| 10 | A5 | MDBT1.9 (P0.03/AIN1) |
| 3 | AREF | C10.2, MDBT1.12 (P0.31/AIN7) |
| 16 | D2 | MDBT1.54 (P0.10/NFC2) |
| 19 | D5 | MDBT1.25 (P1.08) |
| 20 | D6 | MDBT1.23 (P0.07) |
| 21 | D9 | MDBT1.19 (P0.26) |
| 22 | D10 | MDBT1.16 (P0.27) |
| 23 | D11 | MDBT1.22 (P0.06) |
| 24 | D12 | MDBT1.24 (P0.08) |
| 25 | D13 | MDBT1.26 (P1.09) |
| 27 | EN | R12.2 (1), U2.3 (EN) |
| 4 | GND | C1.2, C2.2, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, D2.C, IC2.4 (VSS) and 30 more in the pin evidence |
| 13 | MISO | MDBT1.39 (P0.15) |
| 12 | MOSI | MDBT1.37 (P0.13) |
| 1 | RESET | MDBT1.40 (P0.18/RESET), SW1.B (S), SW1.B' (S1), X2.10 (NRESET) |
| 14 | RXD | MDBT1.48 (P0.24) |
| 11 | SCK | MDBT1.36 (P0.14) |
| 18 | SCL | MDBT1.27 (P0.11) |
| 17 | SDA | MDBT1.29 (P0.12) |
| 15 | TXD | MDBT1.49 (P0.25) |
| 28 | VBAT | C9.2, Q3.3 (D), R12.4 (1), U3.3 (VBAT), X3.2 |
| 26 | VBUS | C6.2, D1.A, D3.A, MDBT1.32 (VBUS), Q3.1 (G), R12.1, U3.4 (VDD), X1.VBUS |
