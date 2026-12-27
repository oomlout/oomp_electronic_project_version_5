# Adafruit HUZZAH ESP8266 Basic Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Analog signals + Digital I/O

Exposes ADC, CH_PD, GND, GPIO12, GPIO13, GPIO14, GPIO16 and more · connects to X1 ESP-12 / D1 1n4148

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ADC | X1.2 (ADC) |
| 3 | CH_PD | R1.1, X1.3 (CH_PD) |
| 10 | GND | C1.2, C2.2, JP1.6, JP5.1, R6.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), U1.2 (GND), X1.9 (GND) |
| 6 | GPIO12 | X1.6 (GPIO12) |
| 7 | GPIO13 | X1.7 (GPIO13) |
| 5 | GPIO14 | X1.5 (GPIO14) |
| 4 | GPIO16 | X1.4 (GPIO16) |
| 1 | RESET_5V | D1.C |
| 9 | VBAT | D6.A |
| 8 | VIN | D5.A, JP1.4 |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, GPIO0, GPIO2, GPIO4, GPIO5, GPIO15 and more · connects to X1 ESP-12 / SW2 KMR2

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, D3.A, R1.2, R4.2, R7.2, U1.5 (OUT), X1.8 (VCC) |
| 1 | GND | C1.2, C2.2, JP1.6, JP4.10, R6.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), U1.2 (GND), X1.9 (GND) |
| 6 | GPIO0 | R2.1, SW2.B (S), SW2.B' (S1), X1.12 (GPIO0) |
| 5 | GPIO2 | R7.1, X1.11 (GPIO2) |
| 7 | GPIO4 | X1.13 (GPIO5) |
| 8 | GPIO5 | X1.14 (GPIO4) |
| 4 | GPIO15 | R6.2, X1.10 (GPIO15) |
| 2 | LDO_EN | R3.2, U1.3 (EN) |
| 9 | RXD_5V | D2.C, JP1.3 |
| 10 | TXD | JP1.2, X1.16 (TXD) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXD_5V, TXD, VIN · connects to D2 1n4148 / X1 ESP-12

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, JP4.10, JP5.1, R6.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), U1.2 (GND), X1.9 (GND) |
| 3 | RXD_5V | D2.C, JP5.9 |
| 2 | TXD | JP5.10, X1.16 (TXD) |
| 4 | VIN | D5.A, JP4.8 |
| 1 | unconnected-(JP1-Pad1) | — |
| 5 | unconnected-(JP1-Pad5) | — |
