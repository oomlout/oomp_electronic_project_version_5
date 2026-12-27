# Pi Wedge · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · SPI access + UART serial

Exposes 3.3V, 5V, CE0, CE1, GND, GP4, MISO and more

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3V0.1 (+), JP3.2, JP8.1 (3.3V), JP8.17 (3.3V) |
| 3 | 5V | C5V0.1 (+), JP3.3, JP8.2 (5V), JP8.4 (5V) |
| 10 | CE0 | JP8.24 (CE0) |
| 11 | CE1 | JP8.26 (CE1) |
| 1 | GND | C3V0.2 (-), C5V0.2 (-), JP3.1, JP4.P$6 (GND), JP8.14 (GND), JP8.20 (GND), JP8.25 (GND), JP8.6 (GND), JP8.9 (GND) |
| 12 | GND | C3V0.2 (-), C5V0.2 (-), JP3.1, JP4.P$6 (GND), JP8.14 (GND), JP8.20 (GND), JP8.25 (GND), JP8.6 (GND), JP8.9 (GND) |
| 4 | GP4 | JP8.7 (GP4) |
| 8 | MISO | JP8.21 (MISO) |
| 9 | MOSI | JP8.19 (MOSI) |
| 6 | RXI | JP4.P$3 (RXI), JP8.10 (RXI) |
| 7 | SCLK | JP8.23 (SCLK) |
| 5 | TXO | JP4.P$2 (TXO), JP8.8 (TXO) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, 5V, GND, GP17, GP18, GP22, GP23 and more

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3V0.1 (+), JP2.2, JP8.1 (3.3V), JP8.17 (3.3V) |
| 3 | 5V | C5V0.1 (+), JP2.3, JP8.2 (5V), JP8.4 (5V) |
| 1 | GND | C3V0.2 (-), C5V0.2 (-), JP2.1, JP2.12, JP4.P$6 (GND), JP8.14 (GND), JP8.20 (GND), JP8.25 (GND), JP8.6 (GND), JP8.9 (GND) |
| 4 | GP17 | JP8.11 (GP17) |
| 5 | GP18 | JP8.12 (GP18#) |
| 6 | GP22 | JP8.15 (GP22) |
| 7 | GP23 | JP8.16 (GP23) |
| 8 | GP24 | JP8.18 (GP24) |
| 9 | GP25 | JP8.22 (GP25) |
| 10 | GP27 | JP8.13 (GP27) |
| 12 | SCL | JP8.5 (SCL) |
| 11 | SDA | JP8.3 (SDA) |
