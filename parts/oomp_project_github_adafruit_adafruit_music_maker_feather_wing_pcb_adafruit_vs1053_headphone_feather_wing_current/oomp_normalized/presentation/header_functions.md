# Adafruit VS1053 Headphone Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather codec and card bus

MISO, MOSI and SCLK accompany MP3CS, XDCS, SD_CS and the DREQ handshake.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C19.1, C20.1, CN1.4 (SD_VDD), FB1.1 (P$1), MIDI0.1, R16.7 (2), R16.8 (2), U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST), U1.6 (IOVDD), U2.1 (VOUT2) and 3 more in the pin evidence |
| 21 | DREQ | JP1.8, U1.8 (DREQ) |
| 4 | GND | C4.2, C5.2, C6.2, C19.2, C20.2, C26.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), FB2.1 (P$1), JP3.13, R16.5 (2) and 8 more in the pin evidence |
| 13 | MISO | CN1.7 (DATA_OUT), JP3.4, U1.30 (SO) |
| 12 | MOSI | CN1.3 (DATA_IN), JP3.5, U1.29 (SI) |
| 20 | MP3CS | JP1.9, R16.2 (1), U1.23 (XCS) |
| 15 | MP3_RX | JP3.2, U1.26 (RX) |
| 27 | Net-(MS1-EN) | JP1.2 |
| 23 | Net-(MS1-GPIO11) | JP1.6 |
| 24 | Net-(MS1-GPIO12) | JP1.5 |
| 25 | Net-(MS1-GPIO13) | JP1.4 |
| 5 | Net-(MS1-GPIOA0) | JP3.12 |
| 6 | Net-(MS1-GPIOA1) | JP3.11 |
| 7 | Net-(MS1-GPIOA2) | JP3.10 |
| 8 | Net-(MS1-GPIOA3) | JP3.9 |
| 9 | Net-(MS1-GPIOA4) | JP3.8 |
| 10 | Net-(MS1-GPIOA5) | JP3.7 |
| 14 | Net-(MS1-GPIORX) | JP3.3 |
| 18 | Net-(MS1-GPIOSCL) | JP1.11 |
| 17 | Net-(MS1-GPIOSDA) | JP1.12 |
| 16 | Net-(MS1-NC) | JP3.1 |
| 11 | SCLK | CN1.5 (SCLK), JP3.6, U1.28 (SCLK) |
| 19 | SD_CS | CN1.2 (CS), JP1.10, R16.1 |
| 26 | USB | JP1.3 |
| 28 | VBAT | JP1.1 |
| 22 | XDCS | JP1.7, U1.13 (XDCS/BSYNC) |
| 3 | unconnected-(MS1-AREF-Pad3) | — |
| 1 | ~{RESET} | RST0.2, SW1.B (S), SW1.B' (S1) |

## JP1 · Codec control

DREQ, MP3CS, XDCS and SD_CS control the codec and card.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | DREQ | MS1.21 (GPIO9), U1.8 (DREQ) |
| 9 | MP3CS | MS1.20 (GPIO6), R16.2 (1), U1.23 (XCS) |
| 2 | Net-(MS1-EN) | MS1.27 (EN) |
| 6 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 11 | Net-(MS1-GPIOSCL) | MS1.18 (GPIOSCL) |
| 12 | Net-(MS1-GPIOSDA) | MS1.17 (GPIOSDA) |
| 10 | SD_CS | CN1.2 (CS), MS1.19 (GPIO5), R16.1 |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |
| 7 | XDCS | MS1.22 (GPIO10), U1.13 (XDCS/BSYNC) |

## JP3 · SPI and control

SCLK, MOSI and MISO serve the codec and card. MP3_RX is a separate receive line.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | C4.2, C5.2, C6.2, C19.2, C20.2, C26.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), FB2.1 (P$1), MS1.4 (GND), R16.5 (2) and 8 more in the pin evidence |
| 4 | MISO | CN1.7 (DATA_OUT), MS1.13 (GPIOMISO), U1.30 (SO) |
| 5 | MOSI | CN1.3 (DATA_IN), MS1.12 (GPIOMOSI), U1.29 (SI) |
| 2 | MP3_RX | MS1.15 (GPIOTX), U1.26 (RX) |
| 12 | Net-(MS1-GPIOA0) | MS1.5 (GPIOA0) |
| 11 | Net-(MS1-GPIOA1) | MS1.6 (GPIOA1) |
| 10 | Net-(MS1-GPIOA2) | MS1.7 (GPIOA2) |
| 9 | Net-(MS1-GPIOA3) | MS1.8 (GPIOA3) |
| 8 | Net-(MS1-GPIOA4) | MS1.9 (GPIOA4) |
| 7 | Net-(MS1-GPIOA5) | MS1.10 (GPIOA5) |
| 3 | Net-(MS1-GPIORX) | MS1.14 (GPIORX) |
| 1 | Net-(MS1-NC) | MS1.16 (NC) |
| 6 | SCLK | CN1.5 (SCLK), MS1.11 (GPIOSCK), U1.28 (SCLK) |

## JP5 · Control contacts

MP3RST reaches U1 and RST0.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MP3RST | C26.1, R2.2, RST0.1, U1.3 (XRESET) |

## JP2 · Stereo outputs

JP2 carries R_OUT and JP4 carries L_OUT, each with AGND.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AGND | C3.2, C8.2, C21.2, C22.2, FB2.2 (P$2), JP4.2, SW1.A (P), SW1.A' (P1), U1.37 (AGND), U1.40 (AGND), U1.41 (AGND), U1.47 (AGND) and 1 more in the pin evidence |
| 1 | R_OUT | C1.-, X1.3-OUTER_SLEEVE (RING2) |

## JP4 · Stereo outputs

JP2 carries R_OUT and JP4 carries L_OUT, each with AGND.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AGND | C3.2, C8.2, C21.2, C22.2, FB2.2 (P$2), JP2.2, SW1.A (P), SW1.A' (P1), U1.37 (AGND), U1.40 (AGND), U1.41 (AGND), U1.47 (AGND) and 1 more in the pin evidence |
| 1 | L_OUT | C2.-, X1.2-TIP (RING3) |
