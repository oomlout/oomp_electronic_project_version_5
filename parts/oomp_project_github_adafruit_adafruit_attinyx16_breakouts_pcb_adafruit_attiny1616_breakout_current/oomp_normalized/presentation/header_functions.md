# Adafruit ATtiny1616 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access + UART serial

Exposes 0, 1, 2, 3, 4, 5, RXD and more · connects to X1 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0 | X1.5 (PA04/TA.4/TD.A/Y0/AIN4) |
| 2 | 1 | X1.6 (PA5/TA.5/TB/TD.B/Y1/AIN5) |
| 3 | 2 | X1.7 (PA06/DAC/Y2/AIN6) |
| 4 | 3 | X1.8 (PA07/Y3/AIN7) |
| 5 | 4 | X1.9 (PB5/TA.2/AIN8) |
| 6 | 5 | X1.10 (PB4/TA.1/AIN9) |
| 7 | RXD | X1.11 (PB3/RX/TA.0) |
| 10 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R6.8 (2), X1.14 (PB0/SCL/TA.0/Y5/AIN11) |
| 9 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R6.7 (2), X1.13 (PB1/SDA/TA.1/Y4/AIN0) |
| 8 | TXD | X1.12 (PB2/TX/TA.2) |

## JP4 · UPDI programming

Exposes 3.3V, 11, 12, 13, 14, 15, 16 and more · connects to X1 ATTINY8X6_QFN / R1 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, SJ1.3, U1.5 (OUT) |
| 10 | 11 | X1.16 (PC1/MISO/TD.D) |
| 9 | 12 | X1.17 (PC2/MOSI) |
| 8 | 13 | X1.18 (PC3/SS/TA.3) |
| 6 | 14 | X1.20 (PA01/TX/MOSI/SDA/AIN1) |
| 5 | 15 | X1.1 (PA02/RX/MISO/SCL/AIN2) |
| 4 | 16 | X1.2 (PA03/SCK/TA.3/AIN3) |
| 3 | GND | C1.2, C3.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D3.C, U1.2 (GND), X1.3 (GND) and 1 more in the pin evidence |
| 7 | UPDI | R1.1, X1.19 (PA0/UPDI/~{RESET}) |
| 1 | VIN | C3.1, SJ1.1, U1.1 (IN), U1.3 (EN) |
