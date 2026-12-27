# Itsy Bitsy Keybow 04 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · I²C access

Connect a controller to the clock and data pair · Exposes D0, D1, D5_5V, D7, D9, D10, D11 and more · connects to RPI1 RASPBERRYPI_BPLUS_BONNETNODIM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | D0 | — |
| 13 | D1 | — |
| 10 | D5_5V | — |
| 9 | D7 | RPI1.33 (GPIO13) |
| 8 | D9 | RPI1.32 (GPIO12) |
| 7 | D10 | RPI1.31 (GPIO6) |
| 6 | D11 | RPI1.38 (GPIO20) |
| 5 | D12 | RPI1.36 (GPIO16) |
| 4 | D13 | — |
| 2 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND) |
| 11 | SCL | RPI1.5 (SCL) |
| 12 | SDA | RPI1.3 (SDA) |
| 1 | VBAT | — |
| 3 | VBUS | — |

## JP7 · SPI access

Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to RPI1 RASPBERRYPI_BPLUS_BONNETNODIM

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | +3V3 | RPI1.1 (3.3V), RPI1.17 (3.3V) |
| 10 | A0 | RPI1.16 (GPIO23) |
| 9 | A1 | RPI1.13 (GPIO27) |
| 8 | A2 | RPI1.11 (GPIO17) |
| 7 | A3 | RPI1.29 (GPIO5) |
| 6 | A4 | RPI1.18 (GPIO24) |
| 5 | A5 | RPI1.15 (GPIO22) |
| 12 | AREF | — |
| 1 | D2 | RPI1.37 (GPIO26) |
| 2 | MISO | RPI1.21 (SPI_MISO) |
| 3 | MOSI | RPI1.19 (SPI_MOSI) |
| 4 | SCK | RPI1.23 (SPI_SCLK) |
| 11 | VHI | RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 14 | ~{RESET} | — |
