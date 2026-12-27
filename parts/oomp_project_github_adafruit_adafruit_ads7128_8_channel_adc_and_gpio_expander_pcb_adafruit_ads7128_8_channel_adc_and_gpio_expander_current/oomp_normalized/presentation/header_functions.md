# Adafruit ADS7128 8 Channel ADC and GPIO Expander · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · ADC bus

SCL/SDA, ADDR and ALERT reach U1 alongside AVDD and DVDD.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADDR | SJ2.1, SJ3.1, U1.11 (ADDR) |
| 6 | ALERT | U1.12 (ALERT) |
| 7 | AVDD | C3.1, C4.1, C7.1, SJ1.1, U1.7 (AVDD) |
| 1 | DVDD | C1.1, C2.1, C6.1, CONN3.2 (V+), CONN4.2 (V+), R2.1, R3.1, R3.2 (1), R3.6 (2), U1.10 (DVDD) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 5 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 5 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.8 (2), U1.13 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), U1.14 (SDA) |

## JP2 · ADC and GPIO

A0–7 reach the configurable channels on U1. Check device setup.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U1.15 (AIN0) |
| 2 | A1 | U1.16 (AIN1) |
| 3 | A2 | U1.1 (AIN2) |
| 4 | A3 | U1.2 (AIN3) |
| 5 | A4 | U1.3 (AIN4) |
| 6 | A5 | U1.4 (AIN5) |
| 7 | A6 | U1.5 (AIN6) |
| 8 | A7 | U1.6 (AIN7) |
