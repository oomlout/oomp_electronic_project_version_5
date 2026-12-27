# Adafruit 2.4in TFT Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS2 · Feather display and touch

SPI serves the display and card. SCL and SDA serve touch sensing.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C4.1, C6.1, CONN1.2 (V+), IC5.3 (VCC), ICSP_CLK1.2, ICSP_CLK2.2, R1.1, R2.1, R3.1, R4.1 and 15 more in the pin evidence |
| 2' | 3.3V | C1.1, C3.1, C4.1, C6.1, CONN1.2 (V+), IC5.3 (VCC), ICSP_CLK1.2, ICSP_CLK2.2, R1.1, R2.1, R3.1, R4.1 and 15 more in the pin evidence |
| 27 | EN | SW2.P1, SW2.P2, TP10.P$1 |
| 27' | EN | SW2.P1, SW2.P2, TP10.P$1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.6 (GND), IC5.1 (GND), Q4.2 (S) and 18 more in the pin evidence |
| 4' | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.6 (GND), IC5.1 (GND), Q4.2 (S) and 18 more in the pin evidence |
| 19 | H | SJ3.1 |
| 19' | H | SJ3.1 |
| 20 | I | SJ2.1 |
| 20' | I | SJ2.1 |
| 21 | J | SJ1.1 |
| 21' | J | SJ1.1 |
| 22 | K | SJ4.1 |
| 22' | K | SJ4.1 |
| 13 | MISO | TP17.P$1, U$10.33 (SDO), X2.7 (DATA_OUT) |
| 13' | MISO | TP17.P$1, U$10.33 (SDO), X2.7 (DATA_OUT) |
| 12 | MOSI | TP16.P$1, U$10.34 (SDI), X2.3 (DATA_IN) |
| 12' | MOSI | TP16.P$1, U$10.34 (SDI), X2.3 (DATA_IN) |
| 3 | AREF | TP6.P$1 |
| 3' | AREF | TP6.P$1 |
| 23 | L | TP25.P$1 |
| 23' | L | TP25.P$1 |
| 24 | M | TP24.P$1 |
| 24' | M | TP24.P$1 |
| 25 | N | TP23.P$1 |
| 25' | N | TP23.P$1 |
| 5 | A | TP8.P$1 |
| 5' | A | TP8.P$1 |
| 6 | B | TP9.P$1 |
| 6' | B | TP9.P$1 |
| 7 | C | TP11.P$1 |
| 7' | C | TP11.P$1 |
| 8 | D | TP12.P$1 |
| 8' | D | TP12.P$1 |
| 9 | E | TP13.P$1 |
| 9' | E | TP13.P$1 |
| 10 | F | TP14.P$1 |
| 10' | F | TP14.P$1 |
| 14 | RX | TP18.P$1 |
| 14' | RX | TP18.P$1 |
| 15 | TX | TP19.P$1 |
| 15' | TX | TP19.P$1 |
| 16 | G | TP20.P$1 |
| 16' | G | TP20.P$1 |
| 26 | USB | TP22.P$1 |
| 26' | USB | TP22.P$1 |
| 28 | VBAT | R10.2, TP21.P$1 |
| 28' | VBAT | R10.2, TP21.P$1 |
| 18 | SCL | CONN1.4 (SCL), IC1.12 (SCL), R8.2, TP26.P$1 |
| 18' | SCL | CONN1.4 (SCL), IC1.12 (SCL), R8.2, TP26.P$1 |
| 11 | SCLK | TP15.P$1, U$10.37 (RS), X2.5 (SCLK) |
| 11' | SCLK | TP15.P$1, U$10.37 (RS), X2.5 (SCLK) |
| 17 | SDA | CONN1.3 (SDA), IC1.11 (SDA), R9.2, TP27.P$1 |
| 17' | SDA | CONN1.3 (SDA), IC1.11 (SDA), R9.2, TP27.P$1 |
| 1 | !RESET | D1.C, SW3.1 (P), TP4.P$1 |
| 1' | !RESET | D1.C, SW3.1 (P), TP4.P$1 |
