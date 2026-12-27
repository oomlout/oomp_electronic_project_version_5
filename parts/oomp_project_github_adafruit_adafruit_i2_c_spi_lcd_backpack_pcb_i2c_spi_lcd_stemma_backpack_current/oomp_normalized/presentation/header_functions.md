# I2C SPI LCD STEMMA Backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · LCD control bus

CLOCK_LV and DATA_LV reach Q2 and the QT ports. LATCH drives IC2 RCK. Check SPIEN0 before using IC1 or IC2.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CLOCK_LV | CONN3.4 (SCL), CONN4.4 (SCL), Q2.1 (S), R3.7 (2) |
| 4 | DATA_LV | CONN3.3 (SDA), CONN4.3 (SDA), Q2.4 (S), R3.5 (2) |
| 1 | GND | C1.2, C2.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.9 (GND) and 11 more in the pin evidence |
| 5 | LATCH | IC2.12 (RCK) |
| 2 | VCC | C5.1, CONN3.2 (V+), CONN4.2 (V+), IC3.3 (~{SHDN}), IC3.5 (VIN), Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1) |

## JP1 · Four-bit LCD

DB4 to DB7, RS and E share IC1 and IC2. R2 sets CONTRAST. Q1 switches LEDK. Contacts 7 to 10 are unassigned.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 5.0V | A0.2, A1.2, A2.1, C1.1, C2.1, C4.1, IC1.18 (VCC), IC2.10 (SCL), IC2.16 (VCC), IC3.1 (5VO), R2.1 (E), R3.1 and 3 more in the pin evidence |
| 2 | 5.0V | A0.2, A1.2, A2.1, C1.1, C2.1, C4.1, IC1.18 (VCC), IC2.10 (SCL), IC2.16 (VCC), IC3.1 (5VO), R2.1 (E), R3.1 and 3 more in the pin evidence |
| 3 | CONTRAST | R2.2 (S) |
| 11 | DB4 | IC1.13 (GP3), IC2.6 (QG) |
| 12 | DB5 | IC1.14 (GP4), IC2.5 (QF) |
| 13 | DB6 | IC1.15 (GP5), IC2.4 (QE) |
| 14 | DB7 | IC1.16 (GP6), IC2.3 (QD) |
| 6 | E | IC1.12 (GP2), IC2.2 (QC) |
| 1 | GND | C1.2, C2.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.9 (GND) and 10 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.9 (GND) and 10 more in the pin evidence |
| 16 | LEDK | Q1.6 (D) |
| 4 | RS | IC1.11 (GP1), IC2.1 (QB) |
| 7 | unconnected-(JP1-Pad7) | — |
| 8 | unconnected-(JP1-Pad8) | — |
| 9 | unconnected-(JP1-Pad9) | — |
| 10 | unconnected-(JP1-Pad10) | — |
