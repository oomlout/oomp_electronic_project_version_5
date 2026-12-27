# Adafruit QT Py ESP32 S2 u FL · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · QT Py input row

Seven pairs of lands carry A0 to A3, SCL, SDA and TX. RX is on JP3.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header/qt_py`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | R2.2, U$15.24 (DAC_2) |
| 1C | A0 | R2.2, U$15.24 (DAC_2) |
| 2 | A1 | U$15.23 (DAC_1) |
| 2C | A1 | U$15.23 (DAC_1) |
| 3 | A2 | U$15.14 (IO9) |
| 3C | A2 | U$15.14 (IO9) |
| 4 | A3 | U$15.13 (IO8) |
| 4C | A3 | U$15.13 (IO8) |
| 6 | SCL | U$15.11 (IO6) |
| 6C | SCL | U$15.11 (IO6) |
| 5 | SDA | U$15.12 (IO7) |
| 5C | SDA | U$15.12 (IO7) |
| 7 | TX | U$15.10 (IO5) |
| 7C | TX | U$15.10 (IO5) |

## JP3 · QT Py SPI row

Seven pairs of lands carry MISO, MOSI, SCK, RX, +5V, 3.3V and ground. TX is on JP1.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header/qt_py`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | +5V | C1.1, D1.C, D2.C, U1.1 (IN), U1.3 (EN) |
| 7C | +5V | C1.1, D1.C, D2.C, U1.1 (IN), U1.3 (EN) |
| 5 | 3.3V | C2.1, C4.1, C5.1, C6.1, C8.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1 and 13 more in the pin evidence |
| 5C | 3.3V | C2.1, C4.1, C5.1, C6.1, C8.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1 and 13 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 26 more in the pin evidence |
| 6C | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 26 more in the pin evidence |
| 3 | MISO | U$15.41 (IO37) |
| 3C | MISO | U$15.41 (IO37) |
| 4 | MOSI | U$15.39 (IO35) |
| 4C | MOSI | U$15.39 (IO35) |
| 1 | RX | U$15.22 (XTAL_32K_N) |
| 1C | RX | U$15.22 (XTAL_32K_N) |
| 2 | SCK | U$15.40 (IO36) |
| 2C | SCK | U$15.40 (IO36) |
