# Adafruit EZ Link Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Module SPI

CLK, MISO, MOSI and CS reach U1 with VBAT and ground.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C4.2, IC1.2 (GND), JP4.1, LED1.C, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND), U2.2 (GND), VBAT0.2 (1) |
| 2 | SPI_CLK | U1.19 (SPI_CLK) |
| 5 | SPI_CS | U1.16 (SPI_CS) |
| 3 | SPI_MISO | U1.18 (SPI_MISO) |
| 4 | SPI_MOSI | U1.17 (SPI_MOSI) |
| 6 | VBAT | D2.A, VBAT0.1 (2) |

## JP1 · +3V3 taps

All assigned contacts share +3V3.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C1.1, IC1.5 (VCC), R1.1, R6.1, R8.2, R10.2, SW1.1 (P), SW1.3 (P1), U1.12 (3.3V), U2.5 (OUT) |

## JP2 · Status

STATE reaches the BlueFruit module directly.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | STATE | U1.10 (AIO_1) |

## JP4 · UART and flow

RXD_5V and DSR_5V reach IC1. TXD reaches U1. Check SJ1 for RTS or DTR.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +5V | C4.1, D2.C, U2.1 (IN), U2.3 (EN) |
| 2 | DSR_5V | IC1.1 (1A) |
| 1 | GND | C1.2, C4.2, IC1.2 (GND), JP5.1, LED1.C, U1.13 (GND), U1.14 (GND), U1.21 (GND), U1.22 (GND), U2.2 (GND), VBAT0.2 (1) |
| 6 | RTS/DTR | SJ1.2 |
| 5 | RXD_5V | IC1.3 (2A), R6.2 |
| 4 | TXD | LED3.C, U1.1 (TXD) |
