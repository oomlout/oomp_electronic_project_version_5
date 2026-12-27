# Sensor Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Button signal

Single contact at S1 and R1. The button section is electrically separate from the other seven.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_1_N$1 | R1.P$1 (1), S1.1 |

## JP2 · Flex signal

Single contact at JP17 pin 2 and R2. The flex section is electrically separate from the other seven.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_2_N$1 | JP17.2, R2.P$1 (1) |

## JP3 · Force signal

Single contact at JP18 pin 2 and R3. The force section is electrically separate from the other seven.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_3_N$1 | JP18.2, R3.P$1 (1) |

## JP4 · Reed signal

Single contact at S2 and R4. The reed section is electrically separate from the other seven.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_6_N$1 | R4.P$1 (1), S2.P$1 (1) |

## JP5 · Temperature signal

Single contact at TMP36 VOUT. The temperature section is electrically separate from the other seven.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_7_N$1 | U1.2 (VOUT) |

## JP6 · Light signal

Single contact at photocell R7 and R5. The light section is electrically separate from the other seven.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_5_N$1 | R5.P$1 (1), R7.1 (P$1) |

## JP7 · Knock signal

Single contact at JP19 pin 2 and R6. The knock section is electrically separate from the other seven.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 2_4_N$1 | JP19.2, R6.P$1 (1) |

## JP8 · Gas signal

Single contact at U2 A1. The gas section is electrically separate from the other seven.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1_N$1 | U2.A1 |

## JP17 · Flex element

Pins 1 and 2 reach JP10 pin 4 and JP2 at R2, respectively. The external element is unspecified.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_2_N$1 | JP2.1, R2.P$1 (1) |
| 1 | 2_2_N$3 | JP10.4 |

## JP18 · Force element

Pins 1 and 2 reach JP11 pin 4 and JP3 at R3, respectively. The external element is unspecified.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_3_N$1 | JP3.1, R3.P$1 (1) |
| 1 | 2_3_N$3 | JP11.4 |

## JP19 · Knock element

Pins 1 and 2 reach JP15 pins 2/3 and JP7 across R6, respectively. The external element is unspecified.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_4_N$1 | JP7.1, R6.P$1 (1) |
| 1 | 2_4_N$2 | JP15.2, JP15.3, R6.P$2 (2) |

## JP10 · Flex connections

Pins 2/3 share a node. That pair and pin 4 reach R2 and JP17 pin 1, respectively. Pin 1 is unassigned.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_2_N$2 | R2.P$2 (2) |
| 3 | 2_2_N$2 | R2.P$2 (2) |
| 4 | 2_2_N$3 | JP17.1 |
| 1 | unconnected-(JP10-Pad1) | — |

## JP11 · Force connections

Pins 2/3 share a node. That pair and pin 4 reach R3 and JP18 pin 1, respectively. Pin 1 is unassigned.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_3_N$2 | R3.P$2 (2) |
| 3 | 2_3_N$2 | R3.P$2 (2) |
| 4 | 2_3_N$3 | JP18.1 |
| 1 | unconnected-(JP11-Pad1) | — |

## JP12 · Reed connections

Pins 2/3 share a node. That pair and pin 4 reach R4 and S2, respectively. Pin 1 is unassigned.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_6_N$2 | R4.P$2 (2) |
| 3 | 2_6_N$2 | R4.P$2 (2) |
| 4 | 2_6_N$3 | S2.P$2 (2) |
| 1 | unconnected-(JP12-Pad1) | — |

## JP13 · Temperature connections

Pins 2/3 share a node. That pair and pin 4 reach U1 GND and VCC, respectively. Pin 1 is unassigned.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_7_N$2 | U1.3 (GND) |
| 3 | 2_7_N$2 | U1.3 (GND) |
| 4 | 2_7_N$3 | U1.1 (VCC) |
| 1 | unconnected-(JP13-Pad1) | — |

## JP14 · Light connections

Pins 2/3 share a node. That pair and pin 4 reach R5 and R7, respectively. Pin 1 is unassigned.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_5_N$2 | R5.P$2 (2) |
| 3 | 2_5_N$2 | R5.P$2 (2) |
| 4 | 2_5_N$3 | R7.2 (P$2) |
| 1 | unconnected-(JP14-Pad1) | — |

## JP15 · Knock connections

Pins 2/3 join JP19 pin 1 and R6. Pins 1 and 4 are unassigned.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_4_N$2 | JP19.1, R6.P$2 (2) |
| 3 | 2_4_N$2 | JP19.1, R6.P$2 (2) |
| 1 | unconnected-(JP15-Pad1) | — |
| 4 | unconnected-(JP15-Pad4) | — |

## JP16 · Gas connections

Pins 2/3 share a node. That pair and pin 4 reach U2 HA and the B1/B2/HB group, respectively. Pin 1 is unassigned.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 1_N$2 | U2.B1, U2.B2, U2.HB |
| 2 | 1_N$3 | U2.HA, UNK1_R1.P$2 (2) |
| 3 | 1_N$3 | U2.HA, UNK1_R1.P$2 (2) |
| 1 | unconnected-(JP16-Pad1) | — |

## JP9 · Button connections

Pins 2/3 share a node. That pair and pin 4 reach R1 and S1, respectively. Pin 1 is unassigned.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2_1_N$2 | R1.P$2 (2) |
| 3 | 2_1_N$2 | R1.P$2 (2) |
| 4 | 2_1_N$3 | S1.3 (2) |
| 1 | unconnected-(JP9-Pad1) | — |
