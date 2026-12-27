# Adafruit Grove and STEMMA QT Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 10 | H | MS1.19 (GPIO5) |
| 9 | I | MS1.20 (GPIO6) |
| 8 | J | MS1.21 (GPIO9) |
| 7 | K | MS1.22 (GPIO10) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | CONN1.4 (SCL), MS1.18 (GPIOSCL), R2.1, X5.4 (SIG_B), X6.4 (SIG_B) |
| 12 | SDA | CONN1.3 (SDA), MS1.17 (GPIOSDA), R1.1, X5.3 (SIG_A), X6.3 (SIG_A) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## MS1 · Feather adapter I/O

SCL, SDA, A0 to A5, RX and TX reach the Feather rows alongside power and ground.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, CONN1.2 (V+), JP6.15, R1.2, R2.2, X1.2 (VCC), X2.2 (VCC), X3.2 (VCC), X4.2 (VCC), X5.2 (VCC), X6.2 (VCC) |
| 5 | A0 | JP6.12, X1.4 (SIG_B) |
| 6 | A1 | JP6.11, X1.3 (SIG_A) |
| 7 | A2 | JP6.10, X2.4 (SIG_B) |
| 8 | A3 | JP6.9, X2.3 (SIG_A) |
| 9 | A4 | JP6.8, X3.4 (SIG_B) |
| 10 | A5 | JP6.7, X3.3 (SIG_A) |
| 3 | AREF | JP6.14 |
| 27 | EN | JP5.2 |
| 16 | G | JP6.1 |
| 4 | GND | C1.2, C2.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), JP6.13, SW3.2 (S), X1.1 (GND), X1.MT1 (GND), X1.MT2 (GND), X2.1 (GND), X2.MT1 (GND) and 13 more in the pin evidence |
| 19 | H | JP5.10 |
| 20 | I | JP5.9 |
| 21 | J | JP5.8 |
| 22 | K | JP5.7 |
| 23 | L | JP5.6 |
| 24 | M | JP5.5 |
| 13 | MISO | JP6.4 |
| 12 | MOSI | JP6.5 |
| 25 | N | JP5.4 |
| 14 | RX | JP6.3, X4.4 (SIG_B) |
| 11 | SCK | JP6.6 |
| 18 | SCL | CONN1.4 (SCL), JP5.11, R2.1, X5.4 (SIG_B), X6.4 (SIG_B) |
| 17 | SDA | CONN1.3 (SDA), JP5.12, R1.1, X5.3 (SIG_A), X6.3 (SIG_A) |
| 15 | TX | JP6.2, X4.3 (SIG_A) |
| 26 | USB | JP5.3 |
| 28 | VBAT | JP5.1 |
| 1 | ~{RESET} | JP6.16, SW3.1 (P) |

## JP6 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, CONN1.2 (V+), MS1.2 (3V), R1.2, R2.2, X1.2 (VCC), X2.2 (VCC), X3.2 (VCC), X4.2 (VCC), X5.2 (VCC), X6.2 (VCC) |
| 12 | A0 | MS1.5 (GPIOA0), X1.4 (SIG_B) |
| 11 | A1 | MS1.6 (GPIOA1), X1.3 (SIG_A) |
| 10 | A2 | MS1.7 (GPIOA2), X2.4 (SIG_B) |
| 9 | A3 | MS1.8 (GPIOA3), X2.3 (SIG_A) |
| 8 | A4 | MS1.9 (GPIOA4), X3.4 (SIG_B) |
| 7 | A5 | MS1.10 (GPIOA5), X3.3 (SIG_A) |
| 14 | AREF | MS1.3 (AREF) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C2.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), MS1.4 (GND), SW3.2 (S), X1.1 (GND), X1.MT1 (GND), X1.MT2 (GND), X2.1 (GND), X2.MT1 (GND) and 13 more in the pin evidence |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 3 | RX | MS1.14 (GPIORX), X4.4 (SIG_B) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX), X4.3 (SIG_A) |
| 16 | ~{RESET} | MS1.1 (~{RESET}), SW3.1 (P) |
