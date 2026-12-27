# Ardu Sensor Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · A2 tap

A2 reaches JP11 pin 3 directly.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A2 | JP11.3 |

## JP2 · A5 tap

A5 reaches JP11 pin 6 directly.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A5 | JP11.6 |

## JP3 · A3 tap

A3 reaches JP11 pin 4 directly.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A3 | JP11.4 |

## JP4 · A4 tap

A4 reaches JP11 pin 5 directly.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | JP11.5 |

## JP15 · Series outputs

Pins 1, 3 and 4 reach D3, D6 and D5 via R1, R3 and R2. Pin 2 returns ground.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP7.2, JP7.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, R4.P$1 (1) and 3 more in the pin evidence |
| 1 | Net-(JP15-Pad1) | R1.2 |
| 3 | Net-(JP15-Pad3) | R3.2 |
| 4 | Net-(JP15-Pad4) | R2.2 |

## JP5 · Sensor rails

Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | JP6.4, JP7.4, JP8.4, JP12.4 |
| 2 | GND | JP6.2, JP6.3, JP7.2, JP7.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 3 | GND | JP6.2, JP6.3, JP7.2, JP7.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 1 | unconnected-(JP5-Pad1) | — |

## JP6 · Sensor rails

Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | JP5.4, JP7.4, JP8.4, JP12.4 |
| 2 | GND | JP5.2, JP5.3, JP7.2, JP7.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 3 | GND | JP5.2, JP5.3, JP7.2, JP7.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 1 | unconnected-(JP6-Pad1) | — |

## JP7 · Sensor rails

Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | JP5.4, JP6.4, JP8.4, JP12.4 |
| 2 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 3 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP8.2, JP8.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 1 | unconnected-(JP7-Pad1) | — |

## JP8 · Sensor rails

Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | JP5.4, JP6.4, JP7.4, JP12.4 |
| 2 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP7.2, JP7.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 3 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP7.2, JP7.3, JP12.2, JP12.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 1 | unconnected-(JP8-Pad1) | — |

## JP11 · Analog row

A0 and A1 drive D1. A2 to A5 break out to JP1 through JP4.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | D1.1 (A) |
| 2 | A1 | D1.6 (A) |
| 3 | A2 | JP1.1 |
| 4 | A3 | JP3.1 |
| 5 | A4 | JP4.1 |
| 6 | A5 | JP2.1 |

## JP12 · Host supply

5V and ground feed the auxiliary headers. RESET reaches S1.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | JP5.4, JP6.4, JP7.4, JP8.4 |
| 2 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP7.2, JP7.3, JP8.2, JP8.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 3 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP7.2, JP7.3, JP8.2, JP8.3, JP14.4, JP15.2, R4.P$1 (1), R5.P$1 (1) and 2 more in the pin evidence |
| 6 | RESET | S1.3 (2) |
| 1 | unconnected-(JP12-Pad1) | — |
| 5 | unconnected-(JP12-Pad5) | — |
| 7 | unconnected-(JP12-Pad7) | — |
| 8 | unconnected-(JP12-Pad8) | — |

## JP13 · Lower outputs

D2, D4 and D7 drive D1. D3, D5 and D6 feed JP15 through resistors.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | D1.2 (A) |
| 5 | D3 | R1.1 |
| 4 | D4 | D1.3 (A) |
| 3 | D5 | R2.1 |
| 2 | D6 | R3.1 |
| 1 | D7 | D1.4 (A) |
| 7 | unconnected-(JP13-Pad7) | — |
| 8 | unconnected-(JP13-Pad8) | — |

## JP14 · Upper outputs

D9 drives the buzzer. D8 and D10 to D13 drive the bargraph.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D8 | D1.5 (A) |
| 9 | D9 | SG1.+ (1) |
| 8 | D10 | D1.7 (A) |
| 7 | D11 | D1.8 (A) |
| 6 | D12 | D1.9 (A) |
| 5 | D13 | D1.10 (A) |
| 4 | GND | JP5.2, JP5.3, JP6.2, JP6.3, JP7.2, JP7.3, JP8.2, JP8.3, JP12.2, JP12.3, JP15.2, R4.P$1 (1) and 3 more in the pin evidence |
| 1 | unconnected-(JP14-Pad1) | — |
| 2 | unconnected-(JP14-Pad2) | — |
| 3 | unconnected-(JP14-Pad3) | — |
