# Adafruit Pi TFT 2.4in HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C5.1, R1.1, R2.1, R3.1, R4.1, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 4 | +5V | C5.1, R1.1, R2.1, R3.1, R4.1, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 1 | 3.3V | C1.1, C2.1, C3.1, IC5.3 (VCC), R5.2, R6.2, R7.2, R8.1, R9.2, R12.1, R13.2, RPI1.1 (3.3V) and 11 more in the pin evidence |
| 17 | 3.3V | C1.1, C2.1, C3.1, IC5.3 (VCC), R5.2, R6.2, R7.2, R8.1, R9.2, R12.1, R13.2, RPI1.1 (3.3V) and 11 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), Q4.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 18 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), Q4.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 18 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), Q4.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 18 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), Q4.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 18 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), Q4.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND) and 18 more in the pin evidence |
| 7 | GPIO4 | RPI1.7 (GPIO4) |
| 11 | GPIO17 | RPI1.11 (GPIO17) |
| 12 | GPIO18 | RPI1.12 (GPIO18), SJ2.1 |
| 15 | GPIO22 | RPI1.15 (GPIO22) |
| 16 | GPIO23 | RPI1.16 (GPIO23) |
| 13 | GPIO27 | RPI1.13 (GPIO27) |
| 21 | MISO | RPI1.21 (SPI_MISO), U$2.33 (SDO), U2.3 (A0/MISO) |
| 19 | MOSI_3V | R11.1, RPI1.19 (SPI_MOSI) |
| 26 | RT_CS_3V | R7.1, RPI1.26 (#SPI_CE1), U2.5 (SDA/CS) |
| 18 | RT_INT | R8.2, RPI1.18 (GPIO24), U2.2 (INT) |
| 10 | RXD | RPI1.10 (RXD) |
| 5 | SCL | RPI1.5 (SCL) |
| 23 | SCLK_3V | R10.1, RPI1.23 (SPI_SCLK) |
| 3 | SDA | RPI1.3 (SDA) |
| 24 | TFT_CS_3V | RPI1.24 (#SPI_CE0), U$2.38 (#CS) |
| 22 | TFT_DC_3V | RPI1.22 (GPIO25), U$2.36 (#WR) |
| 8 | TXD | RPI1.8 (TXD) |

## RPI1 · Pi display and touch

SPI clock and data accompany TFT_CS_3V, RT_CS_3V, TFT_DC_3V and RT_INT.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C5.1, JP2.2, JP2.4, R1.1, R2.1, R3.1, R4.1 |
| 4 | +5V | C5.1, JP2.2, JP2.4, R1.1, R2.1, R3.1, R4.1 |
| 1 | 3.3V | C1.1, C2.1, C3.1, IC5.3 (VCC), JP2.1, JP2.17, R5.2, R6.2, R7.2, R8.1, R9.2, R12.1 and 11 more in the pin evidence |
| 17 | 3.3V | C1.1, C2.1, C3.1, IC5.3 (VCC), JP2.1, JP2.17, R5.2, R6.2, R7.2, R8.1, R9.2, R12.1 and 11 more in the pin evidence |
| 28 | EECLK | R9.1, U1.6 (SCL) |
| 27 | EEDATA | R5.1, U1.5 (SDA) |
| 14 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C5.2, IC5.1 (GND), JP2.14, JP2.20, JP2.25, JP2.6, JP2.9, Q4.2 (S), SJ1.1 and 15 more in the pin evidence |
| 7 | GPIO4 | JP2.7 |
| 29 | GPIO5 | SW2.P$1 |
| 31 | GPIO6 | SW3.P$1 |
| 32 | GPIO12 | SW1.P$1 |
| 33 | GPIO13 | SW4.P$1 |
| 36 | GPIO16 | SW5.P$1 |
| 11 | GPIO17 | JP2.11 |
| 12 | GPIO18 | JP2.12, SJ2.1 |
| 35 | GPIO19 | — |
| 38 | GPIO20 | — |
| 40 | GPIO21 | — |
| 15 | GPIO22 | JP2.15 |
| 16 | GPIO23 | JP2.16 |
| 37 | GPIO26 | — |
| 13 | GPIO27 | JP2.13 |
| 21 | MISO | JP2.21, U$2.33 (SDO), U2.3 (A0/MISO) |
| 19 | MOSI_3V | JP2.19, R11.1 |
| 26 | RT_CS_3V | JP2.26, R7.1, U2.5 (SDA/CS) |
| 18 | RT_INT | JP2.18, R8.2, U2.2 (INT) |
| 10 | RXD | JP2.10 |
| 5 | SCL | JP2.5 |
| 23 | SCLK_3V | JP2.23, R10.1 |
| 3 | SDA | JP2.3 |
| 24 | TFT_CS_3V | JP2.24, U$2.38 (#CS) |
| 22 | TFT_DC_3V | JP2.22, U$2.36 (#WR) |
| 8 | TXD | JP2.8 |
