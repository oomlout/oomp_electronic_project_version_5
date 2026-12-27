# Adafruit VS1053 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Audio decoder SPI and outputs

SCLK, MISO and MOSI expose the control bus alongside L_OUT and R_OUT.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), JP3.5, R9.5 (2), R9.6 (2), R9.7 (2), R10.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 3 | AGND | C8.2, C21.2, C22.2, FB2.2 (P$2), JP3.4, U1.37 (AGND), U1.40 (AGND), U1.41 (AGND), U1.47 (AGND) |
| 4 | AGND | C8.2, C21.2, C22.2, FB2.2 (P$2), JP3.4, U1.37 (AGND), U1.40 (AGND), U1.41 (AGND), U1.47 (AGND) |
| 14 | CS_5V | R9.2 (1), U3.9 (4A) |
| 6 | DREQ | U1.8 (DREQ) |
| 5 | GND | C4.2, C5.2, C6.2, C7.2, C19.2, C20.2, C26.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), FB2.1 (P$1), R8.5 (2) and 16 more in the pin evidence |
| 9 | GND | C4.2, C5.2, C6.2, C7.2, C19.2, C20.2, C26.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), FB2.1 (P$1), R8.5 (2) and 16 more in the pin evidence |
| 2 | L_OUT | C2.- |
| 10 | MISO | CN1.7 (DATA_OUT), U1.30 (SO) |
| 11 | MOSI_5V | U3.5 (2A) |
| 13 | RST_5V | R9.1, U3.3 (1A) |
| 1 | R_OUT | C1.- |
| 12 | SCLK_5V | U3.7 (3A) |
| 15 | SDCS_5V | R9.3 (1), U3.11 (5A) |
| 7 | VIN | C20.1, U2.3 (EN2), U2.4 (EN1), U2.5 (VIN) |
| 16 | XDCS_5V | R9.4 (1), U3.14 (6A) |

## JP3 · Audio decoder inputs and UART

LINE2 and MIC_N/MIC_P expose audio inputs alongside RX, TX and GPIO0 through GPIO7.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), JP2.8, R9.5 (2), R9.6 (2), R9.7 (2), R10.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 4 | AGND | C8.2, C21.2, C22.2, FB2.2 (P$2), JP2.3, JP2.4, U1.37 (AGND), U1.40 (AGND), U1.41 (AGND), U1.47 (AGND) |
| 6 | GPIO0 | R16.1, U1.33 (GPIO0) |
| 7 | GPIO1 | R16.2 (1), U1.34 (GPIO1) |
| 8 | GPIO2 | R16.3 (1), U1.9 (GPIO2/DCLK) |
| 9 | GPIO3 | R16.4 (1), U1.10 (GPIO3/SDATA) |
| 10 | GPIO4 | R8.1, U1.36 (GPIO4/I2S_LROUT) |
| 11 | GPIO5 | R8.2 (1), U1.25 (GPIO5/I2S_MCLK) |
| 12 | GPIO6 | R8.3 (1), U1.11 (GPIO6/I2S_SCLK) |
| 13 | GPIO7 | R8.4 (1), U1.12 (GPIO7/I2S_SDATA) |
| 1 | LINE2 | U1.48 (LINE2) |
| 3 | MIC_N | U1.2 (MIC_N) |
| 2 | MIC_P | U1.1 (MIC_P/LINEIN) |
| 15 | RX_5V | D1.C |
| 16 | SD_DETECT | CN1.CD1 (CARD_DETECT) |
| 14 | TX | U1.27 (TX) |
