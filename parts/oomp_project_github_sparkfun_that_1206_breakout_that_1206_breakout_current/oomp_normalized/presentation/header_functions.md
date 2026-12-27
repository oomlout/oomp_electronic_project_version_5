# THAT 1206 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Receiver output

RCV comes from IC1 OUT. VCC, VNEG and GND supply the receiver.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, IC1.1 (REF), JP1.2 |
| 4 | RCV | IC1.6 (OUT) |
| 3 | VCC | C5.1, D4.A, IC1.7 (VCC) |
| 2 | VNEG | C6.1, D1.C, IC1.4 (VEE) |

## J9 · Sleeve return

J1 EARTH uses GND-ISO. JP1 can tie it to GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND-ISO | C3.2, J1.SLEEVE (EARTH), J2.1, JP1.1 |

## J7 · Ring input

RING reaches IC1 IN- via R1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-PadRING) | J1.RING, R1.1 |

## J3 · Ring normal

J1 RING-NORM contact depends on jack state.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-PadRING-NORM) | J1.RING-NORM |

## J2 · Sleeve return

J1 EARTH uses GND-ISO. JP1 can tie it to GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND-ISO | C3.2, J1.SLEEVE (EARTH), J9.1, JP1.1 |

## J5 · Earth normal

J1 EARTH-NORM contact depends on jack state.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-EARTH-NORM) | J1.SLEEVE-NORM (EARTH-NORM) |

## J8 · Tip input

TIP reaches IC1 IN+ via R2.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-PadTIP) | J1.TIP, R2.1 |

## J4 · Tip normal

J1 TIP-NORM contact depends on jack state.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J1-PadTIP-NORM) | J1.TIP-NORM |
