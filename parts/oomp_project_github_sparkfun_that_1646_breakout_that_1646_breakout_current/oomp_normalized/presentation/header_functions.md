# THAT 1646 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Driver input

Pin 4 feeds IC1 IN. Pins 1 to 3 are GND, VNEG and VCC.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, IC1.3 (GND), JP1.2 |
| 4 | Net-(IC1-IN) | IC1.4 (IN) |
| 3 | VCC | C1.2, D1.2 (C2), D2.2 (C2), IC1.6 (VCC) |
| 2 | VNEG | C2.2, D1.1 (A1), D2.1 (A1), IC1.5 (VEE) |

## J9 · Sleeve return

J6 EARTH uses GND-ISO. JP1 can tie this to circuit ground.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND-ISO | C5.2, C6.2, J3.1, J6.SLEEVE (EARTH), JP1.1 |

## J8 · Ring output

J6 RING receives one balanced leg through L1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(C6-Pad1) | C6.1, J6.RING, L1.2 |

## J5 · Ring normal

J6 RING-NORM contact. Jack state determines the connection.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J5-Pad1) | J6.RING-NORM |

## J3 · Sleeve return

J6 EARTH uses GND-ISO. JP1 can tie this to circuit ground.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND-ISO | C5.2, C6.2, J6.SLEEVE (EARTH), J9.1, JP1.1 |

## J2 · Earth normal

J6 EARTH-NORM contact. Jack state determines the connection.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J6-EARTH-NORM) | J6.SLEEVE-NORM (EARTH-NORM) |

## J7 · Tip output

J6 TIP receives one balanced leg through L2.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(C5-Pad1) | C5.1, J6.TIP, L2.2 |

## J4 · Tip normal

J6 TIP-NORM contact. Jack state determines the connection.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J4-Pad1) | J6.TIP-NORM |
