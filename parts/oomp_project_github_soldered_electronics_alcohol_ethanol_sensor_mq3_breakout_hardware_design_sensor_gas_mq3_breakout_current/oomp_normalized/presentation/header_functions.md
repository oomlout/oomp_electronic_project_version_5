# MQ3 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · MQ analog and threshold outputs

AO taps U1 pins 4 and 6 and the R1 load. D0 is the LM393 output with R3 pull-up and LED branch. Pins 1 and 4 carry GND and 5V.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C2.2, R2.1, R3.2, U1.1 (A), U1.2 (H), U1.3 (A), U2.8 (VCC) |
| 2 | AO | C1.2, R1.2, U1.4 (B), U1.6 (B), U2.3 (1_IN+) |
| 3 | D0 | R3.1, R4.1, U2.1 (1_OUT) |
| 1 | GND | C1.1, C2.1, D1.2 (K), R1.1, R2.3, U1.5 (H), U2.4 (GND) |
