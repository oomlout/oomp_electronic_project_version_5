# Adafruit FT232 H · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + SPI access

Exposes +3V3, +5V, D0/SCL/SCK, D1/SDA/MOSI, D2/SDA/MISO, D3, D4 and more · connects to IC2 FT232HQ / CONN1 STEMMA_I2C_QT

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C9.1, C10.1, CONN1.2 (V+), R3.1, R4.1, R10.2, R11.2, U2.5 (OUT) |
| 2 | +5V | C1.1, IC2.40 (VREGIN), R6.2, U2.1 (IN), U2.3 (EN), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |
| 4 | D0/SCL/SCK | CONN1.4 (SCL), IC2.13 (ADBUS0/TXD), R10.1 |
| 5 | D1/SDA/MOSI | CONN1.3 (SDA), IC2.14 (ADBUS1/RXD), R11.1, SW1.P2 |
| 6 | D2/SDA/MISO | IC2.15 (ADBUS2/RTS#), SW1.O2 |
| 7 | D3 | IC2.16 (ADBUS3/CTS#) |
| 8 | D4 | IC2.17 (ADBUS4/DTR#) |
| 9 | D5 | IC2.18 (ADBUS5/DSR#) |
| 10 | D6 | IC2.19 (ADBUS6/DCD#) |
| 11 | D7 | IC2.20 (ADBUS7/RI#) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, CONN1.1 (GND), CONN1.MT1 (MT) and 24 more in the pin evidence |

## JP2 · FT232H auxiliary bus

C0 through C9 reach IC2 ACBUS0 through ACBUS9 for auxiliary I/O.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | C0 | IC2.21 (ACBUS0/TXDEN) |
| 2 | C1 | IC2.25 (ACBUS1) |
| 3 | C2 | IC2.26 (ACBUS2) |
| 4 | C3 | IC2.27 (ACBUS3/RXLED#) |
| 5 | C4 | IC2.28 (ACBUS4/TXLED#) |
| 6 | C5 | IC2.29 (ACBUS5) |
| 7 | C6 | IC2.30 (ACBUS6) |
| 8 | C7 | IC2.31 (ACBUS7), R6.1, R7.2 |
| 9 | C8 | IC2.32 (ACBUS8), LED2.C |
| 10 | C9 | IC2.33 (ACBUS9), LED1.C |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, CONN1.1 (GND), CONN1.MT1 (MT) and 24 more in the pin evidence |
