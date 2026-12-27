# Simple Light Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · External sensor input

A0 and GND parallel K3. R1 pulls A0 toward 5V and C1 shunts it to GND at U1 pin 3.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A0 | C1.2, K2.2, K3.1, R1.1, U1.3 (1_IN+) |
| 1 | GND | C1.1, C2.1, D1.2 (K), K2.1, K3.2, R4.3, U1.4 (GND) |

## K2 · Analog and threshold outputs

A0 shares K1 and K3 with U1 pin 3. D0 taps U1 pin 1, R2 and the LED branch. Pins 1 and 4 carry GND and 5V.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C2.2, R1.2, R2.2, R4.1, U1.8 (VCC) |
| 2 | A0 | C1.2, K1.2, K3.1, R1.1, U1.3 (1_IN+) |
| 3 | D0 | R2.1, R3.1, U1.1 (1_OUT) |
| 1 | GND | C1.1, C2.1, D1.2 (K), K1.1, K3.2, R4.3, U1.4 (GND) |
