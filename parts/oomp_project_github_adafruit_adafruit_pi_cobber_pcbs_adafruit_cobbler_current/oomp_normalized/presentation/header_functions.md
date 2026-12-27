# Adafruit Cobbler · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access + SPI access

Exposes 3.3V

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP1.1 (3.3V) |
| 6 | N$5 | JP1.11 (GPIO0) |
| 7 | N$6 | JP1.13 (GPIO2) |
| 8 | N$7 | JP1.15 (GPIO3) |
| 4 | N$3 | JP1.7 (GPIO7) |
| 3 | N$2 | JP1.5 (SCL0) |
| 2 | N$1 | JP1.3 (SDA0) |
| 11 | N$10 | JP1.21 (SPI_MISO) |
| 10 | N$9 | JP1.19 (SPI_MOSI) |
| 12 | N$11 | JP1.23 (SPI_SCLK) |
| 5 | N$4 | JP1.9 (DNC) |
| 9 | N$8 | JP1.17 (DNC) |
| 13 | N$12 | JP1.25 (DNC) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 5.0V, GND

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | JP1.2 (5.0V) |
| 3 | GND | JP1.6 (GND) |
| 12 | N$23 | JP1.24 (#SPI_CE0) |
| 13 | N$24 | JP1.26 (#SPI_CE1) |
| 6 | N$17 | JP1.12 (GPIO1) |
| 8 | N$19 | JP1.16 (GPIO4) |
| 9 | N$20 | JP1.18 (GPIO5) |
| 11 | N$22 | JP1.22 (GPIO6) |
| 5 | N$16 | JP1.10 (RXD) |
| 4 | N$15 | JP1.8 (TXD) |
| 2 | N$13 | JP1.4 (DNC) |
| 7 | N$18 | JP1.14 (DNC) |
| 10 | N$21 | JP1.20 (DNC) |
