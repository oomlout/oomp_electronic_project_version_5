# Spark Fun RN 52 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Radio serial and USB

UART_RX and UART_TX accompany USBD+ and USBD-, GPIO and handshake signals.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | R1.2, R2.2, U1.20 (VDD) |
| 18 | AIC0 | U1.3 (AIC0) |
| 19 | GPIO2 | U1.2 (GPIO2) |
| 20 | GPIO3 | U1.1 (GPIO3) |
| 17 | GPIO4 | U1.4 (GPIO4) |
| 16 | GPIO5 | U1.5 (GPIO5) |
| 3 | GPIO6 | U1.18 (GPIO6) |
| 4 | GPIO7 | U1.17 (GPIO7) |
| 11 | GPIO9 | U1.10 (GPIO9) |
| 12 | GPIO10 | U1.9 (GPIO10) |
| 13 | GPIO11 | U1.8 (GPIO11) |
| 15 | GPIO12 | U1.6 (GPIO12) |
| 14 | GPIO13 | U1.7 (GPIO13) |
| 2 | PWREN | U1.19 (PWREN) |
| 7 | UART_CTS | U1.14 (UART_CTS) |
| 8 | UART_RTS | U1.13 (UART_RTS) |
| 5 | UART_RX | U1.16 (UART_RX) |
| 6 | UART_TX | U1.15 (UART_TX) |
| 9 | USBD+ | U1.12 (USBD+) |
| 10 | USBD- | U1.11 (USBD-) |

## JP2 · Radio SPI and audio

SPI clock, data and select share the row with speaker, microphone and PCM signals.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 20 | GND | U1.36 (AGND), U1.G1 (GND9), U1.G2 (GND8), U1.G3 (GND7), U1.G4 (GND6), U1.RFG1 (GND), U1.RFG2 (GND1), U1.RFG3 (GND2), U1.RFG4 (GND3), U1.RFG5 (GND4), U1.RFG6 (GND5) |
| 10 | LED0 | D1.C, U1.30 (LED0) |
| 11 | LED1 | D2.C, U1.29 (LED1) |
| 9 | MIC_BIAS | U1.31 (MIC_BIAS) |
| 8 | MIC_L+ | U1.32 (MIC_L+) |
| 6 | MIC_L- | U1.34 (MIC_L-) |
| 7 | MIC_R+ | U1.33 (MIC_R+) |
| 5 | MIC_R- | U1.35 (MIC_R-) |
| 16 | PCM_CLK | U1.24 (PCM_CLK) |
| 19 | PCM_IN | U1.21 (PCM_IN) |
| 18 | PCM_OUT | U1.22 (PCM_OUT) |
| 17 | PCM_SYNC | U1.23 (PCM_SYNC) |
| 13 | SPI_CLK | U1.27 (SPI_CLK) |
| 14 | SPI_MISO | U1.26 (SPI_MISO) |
| 12 | SPI_MOSI | U1.28 (SPI_MOSI) |
| 15 | SPI_SS | U1.25 (SPI_SS) |
| 1 | SPKR_L+ | U1.40 (SPKR_L+) |
| 3 | SPKR_L- | U1.38 (SPKR_L-) |
| 2 | SPKR_R+ | U1.39 (SPKR_R+) |
| 4 | SPKR_R- | U1.37 (SPKR_R-) |
