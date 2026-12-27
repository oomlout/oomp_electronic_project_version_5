# Adafruit ATtiny8x7 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access + UART serial

Exposes 0, 1, 2, 3, 5, 6, 7 and more · connects to IC2 ATTINY8X7-MU / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0 | IC2.5 (PA04/TA.4/TD.A/Y0/AIN4) |
| 2 | 1 | IC2.6 (PA05/TA.5/TB/TD.B/Y1/AIN5) |
| 3 | 2 | IC2.7 (PA06/DAC/Y2/AIN6) |
| 4 | 3 | IC2.8 (PA07/Y3/AIN7) |
| 6 | 5 | D4.C, IC2.10 (PB6) |
| 7 | 6 | IC2.11 (PB5/TA.2/AIN8) |
| 8 | 7 | IC2.12 (PB4/TA.1/AIN9) |
| 5 | 20 | IC2.2 (PA03/SCK/TA.3/AIN3) |
| 9 | RXD | IC2.13 (PB3/RX/TA.0) |
| 12 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC2.16 (PB0/SCL/TA.0/Y5/AIN11), R6.8 (2) |
| 11 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC2.15 (PB1/SDA/TA.1/Y4/AIN0), R6.7 (2) |
| 10 | TXD | IC2.14 (PB2/TX/TA.2) |

## JP1 · UPDI programming

Exposes 3.3V, 12, 13, 14, 15, 16, 17 and more · connects to IC2 ATTINY8X7-MU / R1 10k

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, SJ1.3, U1.5 (OUT) |
| 12 | 12 | IC2.17 (PC0/SCK/TB/TD.C) |
| 11 | 13 | IC2.18 (PC1/MISO/TD.D) |
| 10 | 14 | IC2.19 (PC2/MOSI) |
| 9 | 15 | IC2.20 (PC3/SS/TA.3) |
| 8 | 16 | IC2.21 (PC4/TA.4) |
| 7 | 17 | IC2.22 (PC5/TA.5) |
| 5 | 18 | IC2.24 (PA01/TX/MOSI/SDA/AIN1) |
| 4 | 19 | IC2.1 (PA02/RX/MISO/SCL/AIN2) |
| 3 | GND | C1.2, C3.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D3.C, IC2.3 (GND), IC2.THERM (GND) and 1 more in the pin evidence |
| 6 | UPDI | IC2.23 (PA0/UPDI/~{RESET}), R1.1 |
| 1 | VIN | C3.1, SJ1.1, U1.1 (IN), U1.3 (EN) |
