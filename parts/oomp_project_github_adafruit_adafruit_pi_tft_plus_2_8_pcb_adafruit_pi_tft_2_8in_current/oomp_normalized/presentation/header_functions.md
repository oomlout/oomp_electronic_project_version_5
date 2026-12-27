# Adafruit Pi TFT+ 2.8in · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Pi display and GPIO

TFT_CS and RT_CS select SPI devices. Host SCL, SDA, RXD and TXD pass through alongside button GPIOs. EECLK and EEDATA reach U1.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C5.1, R1.1, R2.1, R3.1, R4.1, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 4 | +5V | C5.1, R1.1, R2.1, R3.1, R4.1, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 1 | 3.3V | C1.1, C2.1, C3.1, C4.1, IC5.3 (VCC), R6.2, R7.2, R8.1, R9.2, R12.2, R13.2, R14.2 and 12 more in the pin evidence |
| 17 | 3.3V | C1.1, C2.1, C3.1, C4.1, IC5.3 (VCC), R6.2, R7.2, R8.1, R9.2, R12.2, R13.2, R14.2 and 12 more in the pin evidence |
| 28 | EECLK | R14.1, RPI1.28 (EECLK), U1.6 (SCL) |
| 27 | EEDATA | R13.1, RPI1.27 (EEDATA), U1.5 (SDA) |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC5.1 (GND), Q2.2 (S), RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 18 more in the pin evidence |
| 7 | GPIO4 | RPI1.7 (GPIO4) |
| 29 | GPIO5 | RPI1.29 (GPIO5) |
| 31 | GPIO6 | RPI1.31 (GPIO6) |
| 32 | GPIO12 | RPI1.32 (GPIO12) |
| 33 | GPIO13 | RPI1.33 (GPIO13) |
| 36 | GPIO16 | RPI1.36 (GPIO16) |
| 11 | GPIO17 | RPI1.11 (GPIO17), SW3.P$1 |
| 12 | GPIO18 | RPI1.12 (GPIO18), WPJ1.1 |
| 35 | GPIO19 | RPI1.35 (GPIO19) |
| 38 | GPIO20 | RPI1.38 (GPIO20) |
| 40 | GPIO21 | RPI1.40 (GPIO21) |
| 15 | GPIO22 | RPI1.15 (GPIO22), SW1.P$1 |
| 16 | GPIO23 | RPI1.16 (GPIO23), SW4.P$1 |
| 37 | GPIO26 | RPI1.37 (GPIO26) |
| 13 | GPIO27 | RPI1.13 (GPIO27), SW2.P$1 |
| 21 | MISO | RPI1.21 (SPI_MISO), U$2.33 (SDO), U2.3 (A0/MISO) |
| 19 | MOSI_3V | R11.1, RPI1.19 (SPI_MOSI) |
| 26 | RT_CS_3V | R7.1, RPI1.26 (#SPI_CE1), U2.5 (SDA/CS) |
| 18 | RT_INT | R8.2, R18.2, RPI1.18 (GPIO24), U2.2 (INT) |
| 10 | RXD | RPI1.10 (RXD) |
| 5 | SCL | R17.2, RPI1.5 (SCL) |
| 23 | SCLK_3V | R10.1, RPI1.23 (SPI_SCLK) |
| 3 | SDA | R16.2, RPI1.3 (SDA) |
| 24 | TFT_CS_3V | RPI1.24 (#SPI_CE0), U$2.38 (#CS) |
| 22 | TFT_DC_3V | RPI1.22 (GPIO25), U$2.36 (#WR) |
| 8 | TXD | RPI1.8 (TXD) |
