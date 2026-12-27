# adafruit tlc59711 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · RGB group 0

Red, green and blue sinks for group 0 alternate with +15V contacts.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2, JP5.4, JP5.6, JP8.2 and 2 more in the pin evidence |
| 3 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2, JP5.4, JP5.6, JP8.2 and 2 more in the pin evidence |
| 5 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2, JP5.4, JP5.6, JP8.2 and 2 more in the pin evidence |
| 6 | Net-(IC1A-OUTB0) | IC1.5 (OUTB0) |
| 4 | Net-(IC1A-OUTG0) | IC1.4 (OUTG0) |
| 2 | Net-(IC1A-OUTR0) | IC1.3 (OUTR0) |

## JP3 · RGB group 1

Red, green and blue sinks for group 1 alternate with +15V contacts.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP4.3, JP5.2, JP5.4, JP5.6, JP8.2 and 2 more in the pin evidence |
| 3 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP4.3, JP5.2, JP5.4, JP5.6, JP8.2 and 2 more in the pin evidence |
| 5 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP4.3, JP5.2, JP5.4, JP5.6, JP8.2 and 2 more in the pin evidence |
| 6 | Net-(IC1A-OUTB1) | IC1.8 (OUTB1) |
| 4 | Net-(IC1A-OUTG1) | IC1.7 (OUTG1) |
| 2 | Net-(IC1A-OUTR1) | IC1.6 (OUTR1) |

## JP5 · RGB group 3

Red, green and blue sinks for group 3 alternate with +15V contacts.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP8.2 and 2 more in the pin evidence |
| 4 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP8.2 and 2 more in the pin evidence |
| 6 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP8.2 and 2 more in the pin evidence |
| 1 | Net-(IC1A-OUTB3) | IC1.18 (OUTB3) |
| 3 | Net-(IC1A-OUTG3) | IC1.17 (OUTG3) |
| 5 | Net-(IC1A-OUTR3) | IC1.16 (OUTR3) |

## JP8 · RGB group 2

Red, green and blue sinks for group 2 alternate with +15V contacts.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2 and 2 more in the pin evidence |
| 4 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2 and 2 more in the pin evidence |
| 6 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2 and 2 more in the pin evidence |
| 1 | Net-(IC1A-OUTB2) | IC1.15 (OUTB2) |
| 3 | Net-(IC1A-OUTG2) | IC1.14 (OUTG2) |
| 5 | Net-(IC1A-OUTR2) | IC1.13 (OUTR2) |

## JP4 · Serial input

SCKI and SDTI feed IC1 with both +15V and VCC present.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP1.3, JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP5.2, JP5.4 and 4 more in the pin evidence |
| 5 | GND | C1.2 (P$2), C2.2 (P$2), C4.-, IC1.2 (GND), IC1.EXP (PAD), JP1.5, R2.1, R3.2 |
| 2 | SCKI | IC1.10 (SCKI) |
| 1 | SDTI | IC1.9 (SDTI) |
| 4 | VCC | C1.1 (P$1), IC1.20 (VREG), JP1.4, LED1.A |

## JP1 · Serial output

SCKO and SDTO leave IC1 alongside both power rails.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +15V | C2.1 (P$1), C4.+, IC1.19 (VCC), JP2.1, JP2.3, JP2.5, JP3.1, JP3.3, JP3.5, JP4.3, JP5.2, JP5.4 and 4 more in the pin evidence |
| 5 | GND | C1.2 (P$2), C2.2 (P$2), C4.-, IC1.2 (GND), IC1.EXP (PAD), JP4.5, R2.1, R3.2 |
| 2 | SCKO | IC1.11 (SCKO) |
| 1 | SDTO | IC1.12 (SDTO) |
| 4 | VCC | C1.1 (P$1), IC1.20 (VREG), JP4.4, LED1.A |
