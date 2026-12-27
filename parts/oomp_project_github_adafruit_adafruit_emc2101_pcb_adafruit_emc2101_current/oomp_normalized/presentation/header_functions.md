# Adafruit EMC2101 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Fan controller

SCL and SDA reach X1. Pin 6 shares ALERT/TACH with JP2. VCC feeds U2.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, R1.2, R3.1, U2.5 (OUT), X1.1 (VDD) |
| 6 | ALERT/TACH | JP2.4, SJ2.1, X1.6 (ALERT/TACH) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, U2.2 (GND), X1.5 (GND) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.7 (2), X1.8 (SCL) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.6 (2), X1.7 (SDA) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.2 (1), R3.3 (1), R3.5 (2), U2.1 (IN), U2.3 (EN) |

## JP2 · Fan and diode

DP and DN reach X1 sense pins. FAN and ALERT/TACH have optional bias paths via SJ1 and SJ2.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | ALERT/TACH | JP1.6, SJ2.1, X1.6 (ALERT/TACH) |
| 2 | DN | X1.3 (DN) |
| 1 | DP | X1.2 (DP) |
| 3 | FAN | SJ1.1, X1.4 (FAN) |
