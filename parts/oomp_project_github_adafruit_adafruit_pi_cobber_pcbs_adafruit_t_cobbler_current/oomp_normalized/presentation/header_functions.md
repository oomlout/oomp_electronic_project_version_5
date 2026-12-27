# Adafruit T Cobbler · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access + SPI access

Exposes 3.3V, GND

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP1.1 (3.3V), JP1.17 (3.3V) |
| 9 | 3.3V | JP1.1 (3.3V), JP1.17 (3.3V) |
| 13 | GND | JP1.14 (GND), JP1.20 (GND), JP1.25 (GND), JP1.6 (GND), JP1.9 (GND), JP2.10, JP2.3, JP2.7 |
| 5 | GND | JP1.14 (GND), JP1.20 (GND), JP1.25 (GND), JP1.6 (GND), JP1.9 (GND), JP2.10, JP2.3, JP2.7 |
| 4 | Net-(JP1-GPIO4) | JP1.7 (GPIO4) |
| 6 | Net-(JP1-GPIO17) | JP1.11 (GPIO17) |
| 7 | Net-(JP1-GPIO21) | JP1.13 (GPIO21) |
| 8 | Net-(JP1-GPIO22_27) | JP1.15 (GPIO22_27) |
| 3 | Net-(JP1-SCL) | JP1.5 (SCL) |
| 2 | Net-(JP1-SDA) | JP1.3 (SDA) |
| 11 | Net-(JP1-SPI_MISO) | JP1.21 (SPI_MISO) |
| 10 | Net-(JP1-SPI_MOSI) | JP1.19 (SPI_MOSI) |
| 12 | Net-(JP1-SPI_SCLK) | JP1.23 (SPI_SCLK) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 5.0V, GND

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | JP1.2 (5.0V), JP1.4 (5.0V) |
| 2 | 5.0V | JP1.2 (5.0V), JP1.4 (5.0V) |
| 10 | GND | JP1.14 (GND), JP1.20 (GND), JP1.25 (GND), JP1.6 (GND), JP1.9 (GND), JP3.13, JP3.5 |
| 3 | GND | JP1.14 (GND), JP1.20 (GND), JP1.25 (GND), JP1.6 (GND), JP1.9 (GND), JP3.13, JP3.5 |
| 7 | GND | JP1.14 (GND), JP1.20 (GND), JP1.25 (GND), JP1.6 (GND), JP1.9 (GND), JP3.13, JP3.5 |
| 12 | Net-(JP1-#SPI_CE0) | JP1.24 (#SPI_CE0) |
| 13 | Net-(JP1-#SPI_CE1) | JP1.26 (#SPI_CE1) |
| 6 | Net-(JP1-GPIO18) | JP1.12 (GPIO18) |
| 8 | Net-(JP1-GPIO23) | JP1.16 (GPIO23) |
| 9 | Net-(JP1-GPIO24) | JP1.18 (GPIO24) |
| 11 | Net-(JP1-GPIO25) | JP1.22 (GPIO25) |
| 5 | Net-(JP1-RXD) | JP1.10 (RXD) |
| 4 | Net-(JP1-TXD) | JP1.8 (TXD) |
