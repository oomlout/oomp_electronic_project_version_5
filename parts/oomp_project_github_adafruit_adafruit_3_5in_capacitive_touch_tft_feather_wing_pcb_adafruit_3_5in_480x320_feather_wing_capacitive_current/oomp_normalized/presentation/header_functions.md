# Adafruit 3.5in 480x320 Feather Wing Capacitive · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS2 · Feather display and touch

SPI serves the display and card. SCL and SDA serve touch sensing.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C4.1, CONN1.2 (V+), IC1.3 (VDD), R2.2, R3.2, R4.1, R5.2, R6.1, R9.1, TP5.P$1 and 7 more in the pin evidence |
| 2' | 3.3V | C1.1, C3.1, C4.1, CONN1.2 (V+), IC1.3 (VDD), R2.2, R3.2, R4.1, R5.2, R6.1, R9.1, TP5.P$1 and 7 more in the pin evidence |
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
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), ENABLE0.S1 and 15 more in the pin evidence |
| 4' | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), ENABLE0.S1 and 15 more in the pin evidence |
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
| 13 | MISO | TP17.P$1, X2.33 (SDO), X3.7 (DATA_OUT) |
| 13' | MISO | TP17.P$1, X2.33 (SDO), X3.7 (DATA_OUT) |
| 12 | MOSI | TP16.P$1, X2.34 (SDI), X3.3 (DATA_IN) |
| 12' | MOSI | TP16.P$1, X2.34 (SDI), X3.3 (DATA_IN) |
| 25 | N | TP23.P$1 |
| 25' | N | TP23.P$1 |
| 14 | RX | TP18.P$1 |
| 14' | RX | TP18.P$1 |
| 18 | SCL | CONN1.4 (SCL), R4.2, TP26.P$1, X2.44 (TP_SCL) |
| 18' | SCL | CONN1.4 (SCL), R4.2, TP26.P$1, X2.44 (TP_SCL) |
| 11 | SCLK | TP15.P$1, X2.36 (#WR), X3.5 (SCLK) |
| 11' | SCLK | TP15.P$1, X2.36 (#WR), X3.5 (SCLK) |
| 17 | SDA | CONN1.3 (SDA), R9.2, TP27.P$1, X2.45 (TP_SDA) |
| 17' | SDA | CONN1.3 (SDA), R9.2, TP27.P$1, X2.45 (TP_SDA) |
| 15 | TX | TP19.P$1 |
| 15' | TX | TP19.P$1 |
| 26 | USB | D4.A, TP22.P$1 |
| 26' | USB | D4.A, TP22.P$1 |
| 28 | VBAT | D3.A, TP21.P$1 |
| 28' | VBAT | D3.A, TP21.P$1 |
| 1 | ~{RESET} | RESET0.2 (S), TP4.P$1 |
| 1' | ~{RESET} | RESET0.2 (S), TP4.P$1 |
