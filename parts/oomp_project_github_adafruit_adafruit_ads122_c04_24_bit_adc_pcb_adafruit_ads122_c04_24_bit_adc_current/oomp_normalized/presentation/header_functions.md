# Adafruit ADS122 C04 24 Bit ADC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C and control

SCL and SDA share the row with DRDY and RESET.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), FB4.1 (P$1), IC1.2 (DGND), R1.7 (2), R1.8 (2) and 1 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.14 (SCL), R1.3 (1) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.13 (SDA), R1.4 (1) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), FB3.1 (P$1), IC1.11 (DVDD), R1.5 (2), R1.6 (2), R2.2, R3.1, R4.1, SJ1.1 and 1 more in the pin evidence |
| 5 | ~{DRDY} | IC1.12 (~{DRDY}), R3.2 |
| 6 | ~{RESET} | IC1.1 (~{RESET}), R4.2 |

## JP1 · ADC and reference

AIN0–3 and REF_P/N reach IC1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AIN0 | IC1.9 (AIN0) |
| 4 | AIN1 | IC1.8 (AIN1) |
| 3 | AIN2 | IC1.5 (AIN2) |
| 2 | AIN3 | IC1.4 (AIN3) |
| 1 | REF_N | IC1.6 (REF_N) |
| 6 | REF_P | IC1.7 (REF_P) |
