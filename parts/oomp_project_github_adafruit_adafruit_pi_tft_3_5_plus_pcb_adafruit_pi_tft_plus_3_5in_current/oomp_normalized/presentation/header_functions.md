# Adafruit Pi TFT Plus 3.5in · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG.

## JP1 · Pi extension

SCLK, MOSI and MISO share the display and touch bus. TXD, RXD, SCL and SDA only pass through to RPI1.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C16.1, L1.P$1 (1), RPI1.2 (5.0V), RPI1.4 (5.0V), U3.5 (VIN) |
| 4 | +5V | C16.1, L1.P$1 (1), RPI1.2 (5.0V), RPI1.4 (5.0V), U3.5 (VIN) |
| 1 | 3.3V | C1.1, C4.1, IC5.3 (VCC), R2.2, R5.2, R6.2, R7.2, R8.1, R12.2, R13.2, R14.2, RPI1.1 (3.3V) and 11 more in the pin evidence |
| 17 | 3.3V | C1.1, C4.1, IC5.3 (VCC), R2.2, R5.2, R6.2, R7.2, R8.1, R12.2, R13.2, R14.2, RPI1.1 (3.3V) and 11 more in the pin evidence |
| 14 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), R1.1, R11.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 33 more in the pin evidence |
| 20 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), R1.1, R11.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 33 more in the pin evidence |
| 25 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), R1.1, R11.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 33 more in the pin evidence |
| 6 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), R1.1, R11.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 33 more in the pin evidence |
| 9 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), R1.1, R11.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 33 more in the pin evidence |
| 12 | GPIO18 | RPI1.12 (GPIO18), SJ2.1 |
| 15 | GPIO22 | RPI1.15 (GPIO22) |
| 16 | GPIO23 | RPI1.16 (GPIO23) |
| 13 | GPIO27 | RPI1.13 (GPIO27) |
| 21 | MISO | R11.2, RPI1.21 (SPI_MISO), U2.3 (A0/MISO) |
| 19 | MOSI | R3.1, RPI1.19 (SPI_MOSI), U2.7 (MOSI) |
| 7 | Net-(RPI1-GPIO4) | RPI1.7 (GPIO4) |
| 11 | Net-(RPI1-GPIO17) | RPI1.11 (GPIO17) |
| 10 | Net-(RPI1-RXD) | RPI1.10 (RXD) |
| 5 | Net-(RPI1-SCL) | RPI1.5 (SCL) |
| 3 | Net-(RPI1-SDA) | RPI1.3 (SDA) |
| 8 | Net-(RPI1-TXD) | RPI1.8 (TXD) |
| 26 | RT_CS | R7.1, RPI1.26 (#SPI_CE1), U2.5 (SDA/CS) |
| 18 | RT_INT | R8.2, RPI1.18 (GPIO24), U2.2 (INT) |
| 23 | SCLK | R4.1, RPI1.23 (SPI_SCLK), U2.4 (SCLK) |
| 24 | TFT_CS | R5.1, RPI1.24 (#SPI_CE0), X1.38 (#CS) |
| 22 | TFT_DC | RPI1.22 (GPIO25), X1.37 (RS) |

## RPI1 · Pi display host

TFT_CS and RT_CS separate display and touch. EECLK/EEDATA reach U1. UART and main I²C pass to JP1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C16.1, JP1.2, JP1.4, L1.P$1 (1), U3.5 (VIN) |
| 4 | +5V | C16.1, JP1.2, JP1.4, L1.P$1 (1), U3.5 (VIN) |
| 1 | 3.3V | C1.1, C4.1, IC5.3 (VCC), JP1.1, JP1.17, R2.2, R5.2, R6.2, R7.2, R8.1, R12.2, R13.2 and 11 more in the pin evidence |
| 17 | 3.3V | C1.1, C4.1, IC5.3 (VCC), JP1.1, JP1.17, R2.2, R5.2, R6.2, R7.2, R8.1, R12.2, R13.2 and 11 more in the pin evidence |
| 28 | EECLK | R13.1, U1.6 (SCL) |
| 27 | EEDATA | R12.1, U1.5 (SDA) |
| 14 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 20 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 25 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 30 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 34 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 39 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 6 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 9 | GND | C1.2, C4.2, C16.2, C18.2, C20.2, IC5.1 (GND), JP1.14, JP1.20, JP1.25, JP1.6, JP1.9, R1.1 and 30 more in the pin evidence |
| 12 | GPIO18 | JP1.12, SJ2.1 |
| 15 | GPIO22 | JP1.15 |
| 16 | GPIO23 | JP1.16 |
| 13 | GPIO27 | JP1.13 |
| 21 | MISO | JP1.21, R11.2, U2.3 (A0/MISO) |
| 19 | MOSI | JP1.19, R3.1, U2.7 (MOSI) |
| 7 | Net-(RPI1-GPIO4) | JP1.7 |
| 29 | Net-(RPI1-GPIO5) | GPIO5.P$1 |
| 31 | Net-(RPI1-GPIO6) | GPIO6.P$1 |
| 32 | Net-(RPI1-GPIO12) | GPIO12.P$1 |
| 33 | Net-(RPI1-GPIO13) | GPIO13.P$1 |
| 36 | Net-(RPI1-GPIO16) | GPIO16.P$1 |
| 11 | Net-(RPI1-GPIO17) | JP1.11 |
| 35 | Net-(RPI1-GPIO19) | GPIO19.P$1 |
| 38 | Net-(RPI1-GPIO20) | GPIO20.P$1 |
| 40 | Net-(RPI1-GPIO21) | GPIO21.P$1 |
| 37 | Net-(RPI1-GPIO26) | GPIO26.P$1 |
| 10 | Net-(RPI1-RXD) | JP1.10 |
| 5 | Net-(RPI1-SCL) | JP1.5 |
| 3 | Net-(RPI1-SDA) | JP1.3 |
| 8 | Net-(RPI1-TXD) | JP1.8 |
| 26 | RT_CS | JP1.26, R7.1, U2.5 (SDA/CS) |
| 18 | RT_INT | JP1.18, R8.2, U2.2 (INT) |
| 23 | SCLK | JP1.23, R4.1, U2.4 (SCLK) |
| 24 | TFT_CS | JP1.24, R5.1, X1.38 (#CS) |
| 22 | TFT_DC | JP1.22, X1.37 (RS) |
