# Adafruit ESP8266 Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access + SPI access

Exposes EN, GPIO0, GPIO2, GPIO4/SDA, GPIO5/SCL, GPIO12/MISO, GPIO13/MOSI and more · connects to X2 ESP-12 / R7 10K

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R7.1, U2.3 (EN) |
| 8 | GPIO0 | Q2.3 (C), R10.1, X2.12 (GPIO0) |
| 10 | GPIO2 | R9.1, X2.11 (GPIO2) |
| 12 | GPIO4/SDA | X2.13 (GPIO4) |
| 11 | GPIO5/SCL | X2.14 (GPIO5) |
| 5 | GPIO12/MISO | JP1.4, X2.6 (GPIO12) |
| 6 | GPIO13/MOSI | JP1.5, X2.7 (GPIO13) |
| 4 | GPIO14/SCK | JP1.6, X2.5 (GPIO14) |
| 7 | GPIO15 | R6.2, X2.10 (GPIO15) |
| 9 | GPIO16 | X2.4 (GPIO16) |
| 1 | VBAT | C3.1, D4.A, SJ1.2, X1.2 |
| 3 | VBUS | C6.1, CHG0.A, D4.C, IC1.8 (VBUS), R7.2, U2.1 (IN), U3.4 (VDD), X4.VBUS |

## JP1 · SPI access + UART serial

Exposes 3.3V, ADC, CH_PD, GND, GPIO12/MISO, GPIO13/MOSI, GPIO14/SCK and more · connects to X2 ESP-12 / SW2 KMR2

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C2.1, C7.1, C8.1, D3.A, IC1.5 (VIO), IC1.6 (VDD), IC1.7 (REGIN), R1.2, R3.2, R9.2, U2.5 (OUT), X2.8 (VCC) |
| 12 | ADC | X2.2 (ADC) |
| 1 | CH_PD | R1.1, X2.3 (CH_PD) |
| 13 | GND | C2.2, C3.2, C6.2, C7.2, C8.2, IC1.2 (GND), IC1.THERM (TP), R6.1, R8.2, SW2.A (P), SW2.A' (P1), U2.2 (GND) and 10 more in the pin evidence |
| 4 | GPIO12/MISO | JP3.5, X2.6 (GPIO12) |
| 5 | GPIO13/MOSI | JP3.6, X2.7 (GPIO13) |
| 6 | GPIO14/SCK | JP3.4, X2.5 (GPIO14) |
| 16 | RESET | Q1.3 (C), R3.1, SW2.B (S), SW2.B' (S1), X2.1 (RESET) |
| 3 | RXD | R11.2, X2.15 (RXD) |
| 2 | TXD | IC1.20 (RXD), X2.16 (TXD) |
| 7 | unconnected-(JP1-Pad7) | — |
| 8 | unconnected-(JP1-Pad8) | — |
| 9 | unconnected-(JP1-Pad9) | — |
| 10 | unconnected-(JP1-Pad10) | — |
| 11 | unconnected-(JP1-Pad11) | — |
| 14 | unconnected-(JP1-Pad14) | — |
