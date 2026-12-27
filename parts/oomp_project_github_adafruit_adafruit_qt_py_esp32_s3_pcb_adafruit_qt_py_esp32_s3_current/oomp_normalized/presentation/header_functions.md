# Adafruit QT Py ESP32 S3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · QT Py input row

Seven pairs of lands carry A0 to A3, SCL, SDA and TX. RX is on JP3.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header/qt_py`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | X2.24 (IO18) |
| 1C | A0 | X2.24 (IO18) |
| 2 | A1 | X2.23 (IO17) |
| 2C | A1 | X2.23 (IO17) |
| 3 | A2 | X2.14 (IO9) |
| 3C | A2 | X2.14 (IO9) |
| 4 | A3 | X2.13 (IO8) |
| 4C | A3 | X2.13 (IO8) |
| 6 | SCL | X2.11 (IO6) |
| 6C | SCL | X2.11 (IO6) |
| 5 | SDA | X2.12 (IO7) |
| 5C | SDA | X2.12 (IO7) |
| 7 | TX | X2.10 (IO5) |
| 7C | TX | X2.10 (IO5) |

## JP3 · QT Py SPI row

Seven pairs of lands carry MISO, MOSI, SCK, RX, +5V, 3.3V and ground. TX is on JP1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header/qt_py`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | +5V | C1.1, D1.C, D2.C, U1.1 (IN), U1.3 (EN) |
| 7C | +5V | C1.1, D1.C, D2.C, U1.1 (IN), U1.3 (EN) |
| 5 | 3.3V | C2.1, C5.1, C6.1, C8.1, C10.1, C11.1, C14.1, C15.1, C16.1, C19.1, CONN1.2 (V+), L1.1 and 7 more in the pin evidence |
| 5C | 3.3V | C2.1, C5.1, C6.1, C8.1, C10.1, C11.1, C14.1, C15.1, C16.1, C19.1, CONN1.2 (V+), L1.1 and 7 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 24 more in the pin evidence |
| 6C | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 24 more in the pin evidence |
| 3 | MISO | X2.42 (IO37) |
| 3C | MISO | X2.42 (IO37) |
| 4 | MOSI | X2.40 (IO35) |
| 4C | MOSI | X2.40 (IO35) |
| 1 | RX | X2.22 (XTAL_32K_N) |
| 1C | RX | X2.22 (XTAL_32K_N) |
| 2 | SCK | X2.41 (IO36) |
| 2C | SCK | X2.41 (IO36) |
