# Adafruit VS1053 Amp Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather codec and card bus

MISO, MOSI and SCLK accompany MP3CS, XDCS, SD_CS and the DREQ handshake.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C19.1, C20.1, CN1.4 (SD_VDD), FB1.1 (P$1), MIDI0.1, R16.5 (2), R16.7 (2), R16.8 (2), U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST), U1.6 (IOVDD) and 4 more in the pin evidence |
| 5 | A | JP3.12 |
| 6 | B | JP3.11 |
| 7 | C | JP3.10 |
| 8 | D | JP3.9 |
| 21 | DREQ | JP1.8, U1.8 (DREQ) |
| 9 | E | JP3.8 |
| 27 | EN | JP1.2 |
| 10 | F | JP3.7 |
| 16 | G | JP3.1 |
| 4 | GND | C1.2, C4.2, C5.2, C6.2, C19.2, C20.2, C26.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), FB2.1 (P$1), JP3.13 and 16 more in the pin evidence |
| 23 | L | JP1.6 |
| 24 | M | JP1.5 |
| 13 | MISO | CN1.7 (DATA_OUT), JP3.4, U1.30 (SO) |
| 12 | MOSI | CN1.3 (DATA_IN), JP3.5, U1.29 (SI) |
| 20 | MP3CS | JP1.9, R16.2 (1), U1.23 (XCS) |
| 15 | MP3_RX | JP3.2, R16.4 (1), U1.26 (RX) |
| 25 | N | JP1.4 |
| 18 | SCL | JP1.11 |
| 11 | SCLK | CN1.5 (SCLK), JP3.6, U1.28 (SCLK) |
| 17 | SDA | JP1.12 |
| 19 | SD_CS | CN1.2 (CS), JP1.10, R16.1 |
| 14 | UART_RX | JP3.3 |
| 26 | USB | D2.A, JP1.3 |
| 28 | VBAT | D1.A, JP1.1 |
| 22 | XDCS | JP1.7, U1.13 (XDCS/BSYNC) |
| 3 | AREF | — |
| 1 | !RESET | RST0.2, SW1.B (S), SW1.B' (S1) |

## JP1 · Codec control

DREQ, MP3CS, XDCS and SD_CS control the codec and card. SCL and SDA also pass through.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | DREQ | MS1.21 (GPIO9), U1.8 (DREQ) |
| 2 | EN | MS1.27 (EN) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 9 | MP3CS | MS1.20 (GPIO6), R16.2 (1), U1.23 (XCS) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | MS1.18 (GPIOSCL) |
| 12 | SDA | MS1.17 (GPIOSDA) |
| 10 | SD_CS | CN1.2 (CS), MS1.19 (GPIO5), R16.1 |
| 3 | USB | D2.A, MS1.26 (USB) |
| 1 | VBAT | D1.A, MS1.28 (VBAT) |
| 7 | XDCS | MS1.22 (GPIO10), U1.13 (XDCS/BSYNC) |

## JP3 · SPI and control

SCLK, MOSI and MISO serve the codec and card. MP3_RX is a separate receive line.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | A | MS1.5 (GPIOA0) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C4.2, C5.2, C6.2, C19.2, C20.2, C26.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), FB2.1 (P$1), MS1.4 (GND) and 16 more in the pin evidence |
| 4 | MISO | CN1.7 (DATA_OUT), MS1.13 (GPIOMISO), U1.30 (SO) |
| 5 | MOSI | CN1.3 (DATA_IN), MS1.12 (GPIOMOSI), U1.29 (SI) |
| 2 | MP3_RX | MS1.15 (GPIOTX), R16.4 (1), U1.26 (RX) |
| 6 | SCLK | CN1.5 (SCLK), MS1.11 (GPIOSCK), U1.28 (SCLK) |
| 3 | UART_RX | MS1.14 (GPIORX) |

## JP5 · Control contacts

MP3RST reaches U1 and RST0.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MP3RST | C26.1, R2.2, RST0.1, U1.3 (XRESET) |
