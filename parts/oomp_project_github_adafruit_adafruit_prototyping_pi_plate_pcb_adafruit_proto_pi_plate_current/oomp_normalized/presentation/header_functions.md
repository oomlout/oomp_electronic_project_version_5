# Adafruit proto pi plate · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN4 · Spare contacts

Four independent paths parallel CN3 without a host assignment.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | Net-(CN3-Pad1) | CN3.1 |
| 3 | Net-(CN3-Pad2) | CN3.2 |
| 2 | Net-(CN3-Pad3) | CN3.3 |
| 1 | Net-(CN3-Pad4) | CN3.4 |

## JP3 · Pi serial buses

SDA and SCL parallel J1. RXD and TXD parallel J2.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | CN1.1, CN2.3, JP4.1, U$1.1 (3.3V) |
| 6 | GND | CN1.2, CN1.3, CN2.2, CN2.4, JP4.2, U$1.6 (GND) |
| 4 | RXD | J2.1, U$1.10 (RXD) |
| 2 | SCL | J1.1, U$1.5 (SCL0) |
| 1 | SDA | J1.2, U$1.3 (SDA0) |
| 3 | TXD | J2.2, U$1.8 (TXD) |

## JP2 · Pi GPIO

GPIO4 and GPIO17 through GPIO25 as assigned on JP1. Check exact pin order.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO4 | JP1.8, U$1.7 (GPIO7) |
| 8 | GPIO17 | JP1.1, U$1.11 (GPIO0) |
| 7 | GPIO18 | JP1.2, U$1.12 (GPIO1) |
| 6 | GPIO21 | JP1.3, U$1.13 (GPIO2) |
| 5 | GPIO22 | JP1.4, U$1.15 (GPIO3) |
| 4 | GPIO23 | JP1.5, U$1.16 (GPIO4) |
| 3 | GPIO24 | JP1.6, U$1.18 (GPIO5) |
| 2 | GPIO25 | JP1.7, U$1.22 (GPIO6) |

## JP4 · Pi SPI

MISO, MOSI, SCLK and both selects parallel J3 with both supply rails.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | CN1.1, CN2.3, JP3.5, U$1.1 (3.3V) |
| 3 | 5.0V | CN1.4, CN2.1, U$1.2 (5.0V) |
| 2 | GND | CN1.2, CN1.3, CN2.2, CN2.4, JP3.6, U$1.6 (GND) |
| 5 | MISO | J3.4, U$1.21 (SPI_MISO) |
| 4 | MOSI | J3.5, U$1.19 (SPI_MOSI) |
| 6 | SCLK | J3.3, U$1.23 (SPI_SCLK) |
| 7 | SPI_CE0 | J3.2, U$1.24 (#SPI_CE0) |
| 8 | SPI_CE1 | J3.1, U$1.26 (#SPI_CE1) |

## JP5 · SOIC breakout

Each row maps eight separate pins on the isolated U$2 prototype site.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP5-Pad1) | U$2.P$16 |
| 2 | Net-(JP5-Pad2) | U$2.P$15 |
| 3 | Net-(JP5-Pad3) | U$2.P$14 |
| 4 | Net-(JP5-Pad4) | U$2.P$13 |
| 5 | Net-(JP5-Pad5) | U$2.P$12 |
| 6 | Net-(JP5-Pad6) | U$2.P$11 |
| 7 | Net-(JP5-Pad7) | U$2.P$10 |
| 8 | Net-(JP5-Pad8) | U$2.P$9 |

## JP6 · SOIC breakout

Each row maps eight separate pins on the isolated U$2 prototype site.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP6-Pad1) | U$2.P$8 |
| 2 | Net-(JP6-Pad2) | U$2.P$7 |
| 3 | Net-(JP6-Pad3) | U$2.P$6 |
| 4 | Net-(JP6-Pad4) | U$2.P$5 |
| 5 | Net-(JP6-Pad5) | U$2.P$4 |
| 6 | Net-(JP6-Pad6) | U$2.P$3 |
| 7 | Net-(JP6-Pad7) | U$2.P$2 |
| 8 | Net-(JP6-Pad8) | U$2.P$1 |

## U$1 · Pi host

SCL and SDA reach J1. RXD and TXD reach J2. MISO, MOSI, SCLK and both selects reach J3.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | CN1.1, CN2.3, JP3.5, JP4.1 |
| 2 | 5.0V | CN1.4, CN2.1, JP4.3 |
| 6 | GND | CN1.2, CN1.3, CN2.2, CN2.4, JP3.6, JP4.2 |
| 7 | GPIO4 | JP1.8, JP2.1 |
| 11 | GPIO17 | JP1.1, JP2.8 |
| 12 | GPIO18 | JP1.2, JP2.7 |
| 13 | GPIO21 | JP1.3, JP2.6 |
| 15 | GPIO22 | JP1.4, JP2.5 |
| 16 | GPIO23 | JP1.5, JP2.4 |
| 18 | GPIO24 | JP1.6, JP2.3 |
| 22 | GPIO25 | JP1.7, JP2.2 |
| 21 | MISO | J3.4, JP4.5 |
| 19 | MOSI | J3.5, JP4.4 |
| 10 | RXD | J2.1, JP3.4 |
| 5 | SCL | J1.1, JP3.2 |
| 23 | SCLK | J3.3, JP4.6 |
| 3 | SDA | J1.2, JP3.1 |
| 24 | SPI_CE0 | J3.2, JP4.7 |
| 26 | SPI_CE1 | J3.1, JP4.8 |
| 8 | TXD | J2.2, JP3.3 |
| 4 | unconnected-(U$1-DNC-Pad4) | — |
| 9 | unconnected-(U$1-DNC-Pad9) | — |
| 14 | unconnected-(U$1-DNC-Pad14) | — |
| 17 | unconnected-(U$1-DNC-Pad17) | — |
| 20 | unconnected-(U$1-DNC-Pad20) | — |
| 25 | unconnected-(U$1-DNC-Pad25) | — |
