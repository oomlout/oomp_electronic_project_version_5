# Spark Fun Bar Graph Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial input

SERIN goes to IC1. CLOCK, LATCH and CLEAR are common to all stages.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | *CLEAR | IC1.10 (SCL), IC2.10 (SCL), IC3.10 (SCL), IC4.10 (SCL), JP2.6, R1.P$2 (2) |
| 5 | CLOCK | IC1.11 (SCK), IC2.11 (SCK), IC3.11 (SCK), IC4.11 (SCK), JP2.5 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2 (-), IC1.13 (G), IC1.8 (GND), IC2.13 (G), IC2.8 (GND), IC3.13 (G), IC3.8 (GND), IC4.13 (G) and 8 more in the pin evidence |
| 4 | LATCH | IC1.12 (RCK), IC2.12 (RCK), IC3.12 (RCK), IC4.12 (RCK), JP2.4 |
| 3 | SERIN | IC1.14 (SER) |
| 1 | VCC | C1.1, C2.1, C3.1, C4.1, C5.1 (+), IC1.16 (VCC), IC2.16 (VCC), IC3.16 (VCC), IC4.16 (VCC), JP2.1, R1.P$1 (1) |

## JP3 · Spare outputs

Pins 1 and 2 carry nets 31 and 32 from IC4 QG and QH.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 31 | IC4.6 (QG) |
| 2 | 32 | IC4.7 (QH) |

## JP2 · Serial output

SEROUT comes from IC4 QH*. CLOCK, LATCH and CLEAR pass through.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | *CLEAR | IC1.10 (SCL), IC2.10 (SCL), IC3.10 (SCL), IC4.10 (SCL), JP1.6, R1.P$2 (2) |
| 5 | CLOCK | IC1.11 (SCK), IC2.11 (SCK), IC3.11 (SCK), IC4.11 (SCK), JP1.5 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2 (-), IC1.13 (G), IC1.8 (GND), IC2.13 (G), IC2.8 (GND), IC3.13 (G), IC3.8 (GND), IC4.13 (G) and 8 more in the pin evidence |
| 4 | LATCH | IC1.12 (RCK), IC2.12 (RCK), IC3.12 (RCK), IC4.12 (RCK), JP1.4 |
| 3 | SEROUT | IC4.9 (QH*) |
| 1 | VCC | C1.1, C2.1, C3.1, C4.1, C5.1 (+), IC1.16 (VCC), IC2.16 (VCC), IC3.16 (VCC), IC4.16 (VCC), JP1.1, R1.P$1 (1) |
