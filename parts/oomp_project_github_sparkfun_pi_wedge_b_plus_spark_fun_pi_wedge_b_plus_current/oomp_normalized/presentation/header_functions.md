# Spark Fun Pi Wedge B Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · SPI access + UART serial

Exposes 3.3V, 5V, CE0, CE1, GND, GP4, GP5 and more

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3V0.1 (+), JP2.1 (3.3V), JP2.17 (3.3V), JP4.2 |
| 3 | 5V | C5V0.1 (+), JP2.2 (5V), JP2.4 (5V), JP4.3 |
| 9 | CE0 | JP2.24 (CE0) |
| 10 | CE1 | JP2.26 (CE1) |
| 1 | GND | C3V0.2 (-), C5V0.2 (-), JP1.P$6 (GND), JP2.14 (GND), JP2.20 (GND), JP2.25 (GND), JP2.30 (GND), JP2.34 (GND), JP2.39 (GND), JP2.6 (GND), JP2.9 (GND), JP4.1 |
| 11 | GP4 | JP2.7 (GP4) |
| 12 | GP5 | JP2.29 (GP5) |
| 13 | GP6 | JP2.31 (GP6) |
| 14 | GP12 | JP2.32 (GP12) |
| 15 | GP13 | JP2.33 (GP13) |
| 16 | GP16 | JP2.36 (GP16) |
| 17 | GP17 | JP2.11 (GP17) |
| 7 | MISO | JP2.21 (MISO) |
| 8 | MOSI | JP2.19 (MOSI) |
| 5 | RXI | JP1.P$3 (RXI), JP2.10 (RXI) |
| 6 | SCLK | JP2.23 (SCLK) |
| 4 | TXO | JP1.P$2 (TXO), JP2.8 (TXO) |

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, 5V, GND, GP18, GP19, GP20, GP21 and more

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3V0.1 (+), JP2.1 (3.3V), JP2.17 (3.3V), JP3.2 |
| 3 | 5V | C5V0.1 (+), JP2.2 (5V), JP2.4 (5V), JP3.3 |
| 1 | GND | C3V0.2 (-), C5V0.2 (-), JP1.P$6 (GND), JP2.14 (GND), JP2.20 (GND), JP2.25 (GND), JP2.30 (GND), JP2.34 (GND), JP2.39 (GND), JP2.6 (GND), JP2.9 (GND), JP3.1 |
| 17 | GP18 | JP2.12 (GP18#) |
| 16 | GP19 | JP2.35 (GP19) |
| 15 | GP20 | JP2.38 (GP20) |
| 14 | GP21 | JP2.40 (GP21) |
| 13 | GP22 | JP2.15 (GP22) |
| 12 | GP23 | JP2.16 (GP23) |
| 11 | GP24 | JP2.18 (GP24) |
| 10 | GP25 | JP2.22 (GP25) |
| 9 | GP26 | JP2.37 (GP26) |
| 8 | GP27 | JP2.13 (GP27) |
| 5 | ID_SC | JP2.28 (ID_SC) |
| 4 | ID_SD | JP2.27 (ID_SD) |
| 7 | SCL | JP2.5 (SCL) |
| 6 | SDA | JP2.3 (SDA) |
