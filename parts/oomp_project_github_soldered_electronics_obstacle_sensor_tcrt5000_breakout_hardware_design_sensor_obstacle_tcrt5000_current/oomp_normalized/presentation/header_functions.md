# Obstacle Sensor TCRT5000 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · Reflectance and threshold

A0 taps the TCRT5000L collector and R3. D0 reaches U2 pin 1 with R4 pull-up and the LED branch. Pins 1 and 4 carry GND and 5V.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C2.2, R1.2, R2.1, R3.2, R4.2, U2.8 (VCC) |
| 2 | A0 | C1.2, R3.1, U1.Coll, U2.3 (1_IN+) |
| 3 | D0 | R4.1, R5.1, U2.1 (1_OUT) |
| 1 | GND | C1.1, C2.1, D1.2 (K), R2.3, U1.Cath, U1.E, U2.4 (GND) |
