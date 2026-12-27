# Adafruit 3.5in 480x320 Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS2 · Feather display and touch

SCLK, MOSI and MISO serve the display, card and touch controller with separate selects.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C4.1, IC4.3 (VCC), R2.2, R5.2, R6.2, R8.2, R12.1, TP5.P$1, U2.14 (VIO), U2.6 (VCC) and 8 more in the pin evidence |
| 2' | 3.3V | C1.1, C3.1, C4.1, IC4.3 (VCC), R2.2, R5.2, R6.2, R8.2, R12.1, TP5.P$1, U2.14 (VIO), U2.6 (VCC) and 8 more in the pin evidence |
| 5 | A | TP8.P$1 |
| 5' | A | TP8.P$1 |
| 3 | AREF | TP6.P$1 |
| 3' | AREF | TP6.P$1 |
| 6 | B | TP9.P$1 |
| 6' | B | TP9.P$1 |
| 7 | C | TP11.P$1 |
| 7' | C | TP11.P$1 |
| 8 | D | TP12.P$1 |
| 8' | D | TP12.P$1 |
| 9 | E | TP13.P$1 |
| 9' | E | TP13.P$1 |
| 27 | EN | ENABLE0.P2, TP10.P$1 |
| 27' | EN | ENABLE0.P2, TP10.P$1 |
| 10 | F | TP14.P$1 |
| 10' | F | TP14.P$1 |
| 16 | G | TP20.P$1 |
| 16' | G | TP20.P$1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, ENABLE0.S1, ENABLE0.S2, IC4.1 (GND), R1.1 and 12 more in the pin evidence |
| 4' | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, ENABLE0.S1, ENABLE0.S2, IC4.1 (GND), R1.1 and 12 more in the pin evidence |
| 19 | H | SJ3.1 |
| 19' | H | SJ3.1 |
| 20 | I | SJ2.1 |
| 20' | I | SJ2.1 |
| 21 | J | SJ1.1 |
| 21' | J | SJ1.1 |
| 22 | K | SJ4.1 |
| 22' | K | SJ4.1 |
| 23 | L | TP25.P$1 |
| 23' | L | TP25.P$1 |
| 24 | M | TP24.P$1 |
| 24' | M | TP24.P$1 |
| 13 | MISO | TP17.P$1, U2.3 (A0/MISO), X1.7 (DATA_OUT), X2.33 (SDO) |
| 13' | MISO | TP17.P$1, U2.3 (A0/MISO), X1.7 (DATA_OUT), X2.33 (SDO) |
| 12 | MOSI | TP16.P$1, U2.7 (MOSI), X1.3 (DATA_IN), X2.34 (SDI) |
| 12' | MOSI | TP16.P$1, U2.7 (MOSI), X1.3 (DATA_IN), X2.34 (SDI) |
| 25 | N | TP23.P$1 |
| 25' | N | TP23.P$1 |
| 14 | RX | TP18.P$1 |
| 14' | RX | TP18.P$1 |
| 18 | SCL | TP26.P$1 |
| 18' | SCL | TP26.P$1 |
| 11 | SCLK | TP15.P$1, U2.4 (SCLK), X1.5 (SCLK), X2.36 (#WR) |
| 11' | SCLK | TP15.P$1, U2.4 (SCLK), X1.5 (SCLK), X2.36 (#WR) |
| 17 | SDA | TP27.P$1 |
| 17' | SDA | TP27.P$1 |
| 15 | TX | TP19.P$1 |
| 15' | TX | TP19.P$1 |
| 26 | USB | D4.A, TP22.P$1 |
| 26' | USB | D4.A, TP22.P$1 |
| 28 | VBAT | D3.A, TP21.P$1 |
| 28' | VBAT | D3.A, TP21.P$1 |
| 1 | ~{RESET} | SW1.B (S), SW1.B' (S1), TP4.P$1 |
| 1' | ~{RESET} | SW1.B (S), SW1.B' (S1), TP4.P$1 |
