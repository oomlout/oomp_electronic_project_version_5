# Adafruit Pi TFT 2.8inch Resistive PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pi display and GPIO

TFT_CS and RT_CS select SPI devices. Host SCL, SDA, RXD and TXD pass through alongside button GPIOs.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C5.1, IC4.1 (VIN), IC4.3 (EN), R1.1, R2.1, R3.1, R4.1, U$3.2 (5.0V), U$3.4 (5.0V) |
| 4 | +5V | C5.1, IC4.1 (VIN), IC4.3 (EN), R1.1, R2.1, R3.1, R4.1, U$3.2 (5.0V), U$3.4 (5.0V) |
| 1 | 3.3V | U$3.1 (3.3V) |
| 17 | 3.3V@2 | U$3.17 (3.3V) |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.P$2, SW2.P$2, SW3.P$2, SW4.P$2 and 11 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.P$2, SW2.P$2, SW3.P$2, SW4.P$2 and 11 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.P$2, SW2.P$2, SW3.P$2, SW4.P$2 and 11 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.P$2, SW2.P$2, SW3.P$2, SW4.P$2 and 11 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.P$2, SW2.P$2, SW3.P$2, SW4.P$2 and 11 more in the pin evidence |
| 12 | GPIO18 | SW4.P$1, U$3.12 (GPIO18) |
| 13 | GPIO21 | SW3.P$1, U$3.13 (GPIO21) |
| 15 | GPIO22 | SW2.P$1, U$3.15 (GPIO22_27) |
| 16 | GPIO23 | SW1.P$1, U$3.16 (GPIO23) |
| 21 | MISO | U$2.33 (SDO), U$3.21 (SPI_MISO), U2.P$3 (A0/MISO) |
| 19 | MOSI_3V | R11.1, U$3.19 (SPI_MOSI) |
| 7 | Net-(U$3-GPIO4) | U$3.7 (GPIO4) |
| 11 | Net-(U$3-GPIO17) | U$3.11 (GPIO17) |
| 10 | Net-(U$3-RXD) | U$3.10 (RXD) |
| 5 | Net-(U$3-SCL) | U$3.5 (SCL) |
| 3 | Net-(U$3-SDA) | U$3.3 (SDA) |
| 8 | Net-(U$3-TXD) | U$3.8 (TXD) |
| 26 | RT_CS_3V | R7.1, U$3.26 (#SPI_CE1), U2.P$5 (SDA/CS) |
| 18 | RT_INT | R8.2, U$3.18 (GPIO24), U2.P$2 (INT) |
| 23 | SCLK_3V | R10.1, U$3.23 (SPI_SCLK) |
| 24 | TFT_CS_3V | U$2.38 (#CS), U$3.24 (#SPI_CE0) |
| 22 | TFT_DC_3V | U$2.36 (#WR), U$3.22 (GPIO25) |
