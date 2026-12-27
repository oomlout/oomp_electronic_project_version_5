# Adafruit ADS1115 ADC STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** ADS1115 project versus ADS1015IDGST device. Verify fitted variant against the source BOM and exact device pinout.

## JP2 · ADC control

SCL and SDA reach U1. Pins 5 and 6 are ADDR and ALERT.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADDR | R1.1, SJ1.1, U1.1 (ADDR) |
| 6 | ALERT | R1.2 (1), U1.2 (ALERT) |
| 2 | GND | C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, FB4.1 (P$1), R1.8 (2) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R1.4 (1), U1.10 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R1.3 (1), U1.9 (SDA) |
| 1 | VCC | C3.1, CONN3.2 (V+), CONN4.2 (V+), FB3.1 (P$1), R1.5 (2), R1.6 (2), R1.7 (2), SJ1.2, SJ2.2 |

## JP1 · ADC inputs

AIN0 through AIN3 use pins 5 down to 2 between AVDD and AGND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | AGND | C1.1, C5.2, FB4.2 (P$2), U1.3 (GND) |
| 5 | AIN0 | U1.4 (AIN0) |
| 4 | AIN1 | U1.5 (AIN1) |
| 3 | AIN2 | U1.6 (AIN2) |
| 2 | AIN3 | U1.7 (AIN3) |
| 1 | AVDD | C1.2, C5.1, FB3.2 (P$2), U1.8 (VDD) |
