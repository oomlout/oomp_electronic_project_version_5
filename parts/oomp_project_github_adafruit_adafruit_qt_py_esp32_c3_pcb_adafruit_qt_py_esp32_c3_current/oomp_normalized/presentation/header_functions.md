# Adafruit QT Py ESP32 C3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · QT Py input row

Seven pairs of lands carry A0 to A3, SCL, SDA and TX. RX is on JP3.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header/qt_py`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U2.9 (MTMS/GPIO4) |
| 1C | A0 | U2.9 (MTMS/GPIO4) |
| 2 | A1 | U2.8 (GPIO3) |
| 2C | A1 | U2.8 (GPIO3) |
| 3 | A2 | U2.5 (GPIO1/XTAL_32K-) |
| 3C | A2 | U2.5 (GPIO1/XTAL_32K-) |
| 4 | A3 | U2.4 (GPIO0/XTAL_32K+) |
| 4C | A3 | U2.4 (GPIO0/XTAL_32K+) |
| 6 | SCL | CONN1.4 (SCL), U2.12 (MTCK/GPIO6) |
| 6C | SCL | CONN1.4 (SCL), U2.12 (MTCK/GPIO6) |
| 5 | SDA | CONN1.3 (SDA), U2.10 (MTDI/GPIO5) |
| 5C | SDA | CONN1.3 (SDA), U2.10 (MTDI/GPIO5) |
| 7 | TX | R4.2 |
| 7C | TX | R4.2 |

## JP3 · QT Py SPI row

Seven pairs of lands carry MISO, MOSI, SCK, RX, +5V, 3.3V and ground. TX is on JP1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header/qt_py`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | +5V | C1.1, D1.C, D2.C, U1.1 (IN), U1.3 (EN) |
| 7C | +5V | C1.1, D1.C, D2.C, U1.1 (IN), U1.3 (EN) |
| 5 | 3.3V | C2.1, C4.1, C6.1, C8.1, C10.1, C14.1, C15.1, C16.1, CONN1.2 (V+), L1.1, LED1.2 (VDD), R1.1 and 7 more in the pin evidence |
| 5C | 3.3V | C2.1, C4.1, C6.1, C8.1, C10.1, C14.1, C15.1, C16.1, CONN1.2 (V+), L1.1, LED1.2 (VDD), R1.1 and 7 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2, C15.2 and 17 more in the pin evidence |
| 6C | GND | C1.2, C2.2, C3.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2, C15.2 and 17 more in the pin evidence |
| 3 | MISO | R7.2, U2.14 (GPIO8) |
| 3C | MISO | R7.2, U2.14 (GPIO8) |
| 4 | MOSI | U2.13 (MTDO/GPIO7) |
| 4C | MOSI | U2.13 (MTDO/GPIO7) |
| 1 | RX | U2.27 (U0RXD/GPIO20) |
| 1C | RX | U2.27 (U0RXD/GPIO20) |
| 2 | SCK | U2.16 (GPIO10) |
| 2C | SCK | U2.16 (GPIO10) |
