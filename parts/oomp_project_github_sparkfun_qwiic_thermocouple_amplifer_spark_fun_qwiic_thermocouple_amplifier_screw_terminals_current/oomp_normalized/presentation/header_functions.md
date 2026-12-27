# Spark Fun Qwiic Thermocouple Amplifier Screw Terminals · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Thermocouple I²C

SDA and SCL reach U1, J2 and J3. Check JP2 for pull-ups.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J2.2, J3.2, JP2.2, JP3.1, R3.2, U1.8 (VDD) |
| 1 | GND | C1.2, D1.C, J2.1, J3.1, JP1.2, R2.P$1 (1), U1.1 (GND), U1.10 (GND), U1.13 (GND), U1.17 (GND), U1.18 (GND), U1.21 (GND) and 5 more in the pin evidence |
| 4 | SCL | J2.4, J3.4, R5.1, U1.19 (SCL) |
| 3 | SDA | J2.3, J3.3, R4.1, U1.20 (SDA) |

## J4 · Thermocouple alerts

ALT1 to ALT4 reach U1 alert pins 11, 12, 14 and 15.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{ALT1} | U1.11 (ALERT1) |
| 2 | ~{ALT2} | U1.12 (ALERT2) |
| 3 | ~{ALT3} | U1.14 (ALERT3) |
| 4 | ~{ALT4} | U1.15 (ALERT4) |
