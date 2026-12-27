# Adafruit T Cobbler Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | JP2.10, JP2.15, JP2.17, JP2.3, JP2.7, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND) and 1 more in the pin evidence |
| 20 | GND | JP2.10, JP2.15, JP2.17, JP2.3, JP2.7, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND) and 1 more in the pin evidence |
| 5 | GND | JP2.10, JP2.15, JP2.17, JP2.3, JP2.7, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND) and 1 more in the pin evidence |
| 1 | Net-(JP1-Pad1) | X1.1 (3.3V) |
| 9 | Net-(JP1-Pad9) | X1.17 (3.3V) |
| 15 | Net-(X1-GPIO5) | X1.29 (GPIO5) |
| 16 | Net-(X1-GPIO6) | X1.31 (GPIO6) |
| 17 | Net-(X1-GPIO13) | X1.33 (GPIO13) |
| 18 | Net-(X1-GPIO19) | X1.35 (GPIO19) |
| 19 | Net-(X1-GPIO26) | X1.37 (GPIO26) |
| 4 | Net-(X1-GPIO_GCLK/GPIO4) | X1.7 (GPIO_GCLK/GPIO4) |
| 6 | Net-(X1-GPIO_GEN0/GPIO17) | X1.11 (GPIO_GEN0/GPIO17) |
| 7 | Net-(X1-GPIO_GEN2/GPIO27) | X1.13 (GPIO_GEN2/GPIO27) |
| 8 | Net-(X1-GPIO_GEN3/GPIO22) | X1.15 (GPIO_GEN3/GPIO22) |
| 14 | Net-(X1-RESERVED/ID_SD) | X1.27 (RESERVED/ID_SD) |
| 3 | Net-(X1-SCL1/GPIO3) | X1.5 (SCL1/GPIO3) |
| 2 | Net-(X1-SDA1/GPIO2) | X1.3 (SDA1/GPIO2) |
| 11 | Net-(X1-SPI_MISO/GPIO9) | X1.21 (SPI_MISO/GPIO9) |
| 10 | Net-(X1-SPI_MOSI/GPIO10) | X1.19 (SPI_MOSI/GPIO10) |
| 12 | Net-(X1-SPI_SCLK/GPIO11) | X1.23 (SPI_SCLK/GPIO11) |

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes GND

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | JP1.13, JP1.20, JP1.5, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND), X1.9 (GND) |
| 15 | GND | JP1.13, JP1.20, JP1.5, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND), X1.9 (GND) |
| 17 | GND | JP1.13, JP1.20, JP1.5, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND), X1.9 (GND) |
| 3 | GND | JP1.13, JP1.20, JP1.5, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND), X1.9 (GND) |
| 7 | GND | JP1.13, JP1.20, JP1.5, X1.14 (GND), X1.20 (GND), X1.25 (GND), X1.30 (GND), X1.34 (GND), X1.39 (GND), X1.6 (GND), X1.9 (GND) |
| 1 | Net-(JP2-Pad1) | X1.2 (5.0V), X1.4 (5.0V) |
| 2 | Net-(JP2-Pad1) | X1.2 (5.0V), X1.4 (5.0V) |
| 13 | Net-(X1-GPIO7/SPI_CE1_N) | X1.26 (GPIO7/SPI_CE1_N) |
| 12 | Net-(X1-GPIO9/SPI_CE0_N) | X1.24 (GPIO9/SPI_CE0_N) |
| 16 | Net-(X1-GPIO12) | X1.32 (GPIO12) |
| 4 | Net-(X1-GPIO14/TXD0) | X1.8 (GPIO14/TXD0) |
| 5 | Net-(X1-GPIO15/RXD0) | X1.10 (GPIO15/RXD0) |
| 18 | Net-(X1-GPIO16) | X1.36 (GPIO16) |
| 6 | Net-(X1-GPIO18/GPIO_GEN1) | X1.12 (GPIO18/GPIO_GEN1) |
| 19 | Net-(X1-GPIO20) | X1.38 (GPIO20) |
| 20 | Net-(X1-GPIO21) | X1.40 (GPIO21) |
| 8 | Net-(X1-GPIO23/GPIO_GEN4) | X1.16 (GPIO23/GPIO_GEN4) |
| 9 | Net-(X1-GPIO24/GPIO_GEN5) | X1.18 (GPIO24/GPIO_GEN5) |
| 11 | Net-(X1-GPIO25/GPIO_GEN6) | X1.22 (GPIO25/GPIO_GEN6) |
| 14 | Net-(X1-ID_SC/RESERVED) | X1.28 (ID_SC/RESERVED) |
