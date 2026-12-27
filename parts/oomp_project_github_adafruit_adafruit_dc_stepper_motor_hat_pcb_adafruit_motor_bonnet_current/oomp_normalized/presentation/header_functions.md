# Adafruit Motor Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Pi signal row

SCL/SDA reach U2. SPI, RXD/TXD and GPIO share the Pi row.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16) |
| 6 | GPIO17 | RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 7 | GPIO18 | RPI1.12 (GPIO18), RPI1.S12 (GPIO18) |
| 23 | GPIO19 | RPI1.35 (GPIO19), RPI1.S35 (GPIO19) |
| 24 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |
| 25 | GPIO21 | RPI1.40 (GPIO21), RPI1.S40 (GPIO21) |
| 9 | GPIO22 | RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | CONN2.4 (SCL), RPI1.5 (SCL), RPI1.S5 (SCL), U2.26 (SCL) |
| 1 | SDA | CONN2.3 (SDA), RPI1.3 (SDA), RPI1.S3 (SDA), U2.27 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP1 · PWM outputs

U2 channels PWM0, PWM1, PWM14 and PWM15 bypass the motor stages.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWM0 | U2.6 (PWM0) |
| 2 | PWM1 | U2.7 (PWM1) |
| 3 | PWM14 | U2.21 (PWM14) |
| 4 | PWM15 | U2.22 (PWM15) |

## RPI1 · Pi motor control

SCL and SDA serve motor control. The 5 V label has no other endpoint.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | A0.1, A1.1, A2.1, A3.2, A4.2, C1.1, C3.1, C6.1, C10.1, CONN2.2 (V+), IC1.19 (STBY), IC1.20 (VCC) and 4 more in the pin evidence |
| 17 | 3.3V | A0.1, A1.1, A2.1, A3.2, A4.2, C1.1, C3.1, C6.1, C10.1, CONN2.2 (V+), IC1.19 (STBY), IC1.20 (VCC) and 4 more in the pin evidence |
| S1 | 3.3V | A0.1, A1.1, A2.1, A3.2, A4.2, C1.1, C3.1, C6.1, C10.1, CONN2.2 (V+), IC1.19 (STBY), IC1.20 (VCC) and 4 more in the pin evidence |
| S17 | 3.3V | A0.1, A1.1, A2.1, A3.2, A4.2, C1.1, C3.1, C6.1, C10.1, CONN2.2 (V+), IC1.19 (STBY), IC1.20 (VCC) and 4 more in the pin evidence |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| S2 | 5.0V | — |
| S4 | 5.0V | — |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 20 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 25 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 30 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 34 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 39 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 6 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 9 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S14 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S20 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S25 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S30 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S34 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S39 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S6 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| S9 | GND | C1.2, C3.2, C4.-, C5.-, C6.2, C10.2, CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), IC1.10 (PGND2'), IC1.18 (GND), IC1.3 (PGND1) and 20 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| S7 | GPIO4 | CONN1.5 |
| 29 | GPIO5 | CONN1.18 |
| S29 | GPIO5 | CONN1.18 |
| 31 | GPIO6 | CONN1.19 |
| S31 | GPIO6 | CONN1.19 |
| 32 | GPIO12 | CONN1.20 |
| S32 | GPIO12 | CONN1.20 |
| 33 | GPIO13 | CONN1.21 |
| S33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| S36 | GPIO16 | CONN1.22 |
| 11 | GPIO17 | CONN1.6 |
| S11 | GPIO17 | CONN1.6 |
| 12 | GPIO18 | CONN1.7 |
| S12 | GPIO18 | CONN1.7 |
| 35 | GPIO19 | CONN1.23 |
| S35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24 |
| S38 | GPIO20 | CONN1.24 |
| 40 | GPIO21 | CONN1.25 |
| S40 | GPIO21 | CONN1.25 |
| 15 | GPIO22 | CONN1.9 |
| S15 | GPIO22 | CONN1.9 |
| 16 | GPIO23 | CONN1.10 |
| S16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| S18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | CONN1.12 |
| S22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | — |
| S37 | GPIO26 | — |
| 13 | GPIO27 | CONN1.8 |
| S13 | GPIO27 | CONN1.8 |
| 10 | RXD | CONN1.4 |
| S10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, CONN2.4 (SCL), U2.26 (SCL) |
| S5 | SCL | CONN1.2, CONN2.4 (SCL), U2.26 (SCL) |
| 3 | SDA | CONN1.1, CONN2.3 (SDA), U2.27 (SDA) |
| S3 | SDA | CONN1.1, CONN2.3 (SDA), U2.27 (SDA) |
| 24 | SPI_CE0 | CONN1.16 |
| S24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| S26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| S21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| S19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| S23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3 |
| S8 | TXD | CONN1.3 |
