# ACS723 Low Current Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Current path

Pin 1 joins J2 and U1 IP− pins 3/4. Pin 2 joins J1 and U1 IP+ pins 1/2. Separate from VO.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | IP+ | J1.P$1 (1), U1.1 (IP+), U1.2 (IP+) |
| 1 | IP- | J2.P$1 (1), U1.3 (IP-), U1.4 (IP-) |

## JP3 · Amplified current output

Pin 2 is VO at U2 OUT after gain and offset adjustment. Pins 1 and 3 are VCC and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C2.2, C3.2, C4.1, C5.2, JP1.1, U1.5 (GND), U2.2 (P$V-), VR2.1 (CW) |
| 1 | VCC | C3.1, C4.2, R5.2, U1.8 (VCC), U2.5 (P$V+), VR2.3 (CCW) |
| 2 | VO | C1.1, R1.1, U2.1 (OUT) |
