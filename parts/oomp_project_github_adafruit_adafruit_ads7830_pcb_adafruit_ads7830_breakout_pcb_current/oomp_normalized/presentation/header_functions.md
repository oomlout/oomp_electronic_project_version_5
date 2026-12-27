# Adafruit ADS7830 Breakout PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · ADC and bias

SCL and SDA reach IC1. REF, COM and both address lines are exposed.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | ADDR0 | IC1.12 (ADDR0), R3.6 (2), SJ2.1 |
| 8 | ADDR1 | IC1.13 (ADDR1), R3.5 (2), SJ3.1 |
| 6 | COM | IC1.11 (COM), SJ4.2 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.9 (GND) and 3 more in the pin evidence |
| 5 | REF | C1.1, IC1.10 (REF), SJ1.1 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.14 (SCL), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.15 (SDA), R3.7 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R2.1, R3.1, R3.2 (1), SJ2.2, SJ3.2, SJ5.2 |

## JP2 · ADC channels

Pins 1 to 8 go directly to ADC channels A0 to A7.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | IC1.1 (AIN0) |
| 2 | A1 | IC1.2 (AIN1) |
| 3 | A2 | IC1.3 (AIN2) |
| 4 | A3 | IC1.4 (AIN3) |
| 5 | A4 | IC1.5 (AIN4) |
| 6 | A5 | IC1.6 (AIN5) |
| 7 | A6 | IC1.7 (AIN6) |
| 8 | A7 | IC1.8 (AIN7) |
