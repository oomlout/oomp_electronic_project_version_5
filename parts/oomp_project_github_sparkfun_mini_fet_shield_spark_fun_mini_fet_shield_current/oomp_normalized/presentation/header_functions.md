# Spark Fun Mini FET Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino Mini gate control

Eight GPIO paths reach the gates of the four dual MOSFETs alongside VCC and ground.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 23 | GND | C1.2, C2.C (-), C3.C (-), JP2.1, JP2.2, JP2.3, JP2.4, JP4.2, Q1.S1 (S), Q1.S2 (S), Q2.S1 (S), Q2.S2 (S) and 15 more in the pin evidence |
| 5 | Net-(Q1A-G) | Q1.G1 (G), R10.2 |
| 6 | Net-(Q1B-G) | Q1.G2 (G), R11.2 |
| 7 | Net-(Q2A-G) | Q2.G1 (G), R12.2 |
| 8 | Net-(Q2B-G) | Q2.G2 (G), R13.2 |
| 9 | Net-(Q3A-G) | Q3.G1 (G), R14.2 |
| 10 | Net-(Q3B-G) | Q3.G2 (G), R15.2 |
| 11 | Net-(Q4A-G) | Q4.G1 (G), R16.2 |
| 12 | Net-(Q4B-G) | Q4.G2 (G), R2.2 |
| 13 | Net-(U2-10) | JP3.1 |
| 14 | Net-(U2-11) | JP3.2 |
| 15 | Net-(U2-12) | JP3.3 |
| 16 | Net-(U2-13) | JP3.4 |
| 21 | VCC | C2.A (+), JP2.10, JP2.11, JP2.12, JP2.5, JP2.6, JP2.7, JP2.8, JP2.9, R1.2, U1.2 (VOUT) |
| 17 | unconnected-(U2-A0-Pad17) | — |
| 18 | unconnected-(U2-A1-Pad18) | — |
| 19 | unconnected-(U2-A2-Pad19) | — |
| 20 | unconnected-(U2-A3-Pad20) | — |
| 4 | unconnected-(U2-GND-Pad4) | — |
| 24 | unconnected-(U2-RAW-Pad24) | — |
| 3 | unconnected-(U2-RST-Pad3) | — |
| 22 | unconnected-(U2-RST2-Pad22) | — |
| 2 | unconnected-(U2-RX1-Pad2) | — |
| 1 | unconnected-(U2-TX0-Pad1) | — |

## JP4 · Input supply

The C3 positive node and ground reach the boost input.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.C (-), C3.C (-), JP2.1, JP2.2, JP2.3, JP2.4, Q1.S1 (S), Q1.S2 (S), Q2.S1 (S), Q2.S2 (S), Q3.S1 (S) and 15 more in the pin evidence |
| 1 | Net-(C3-+) | C3.A (+), U1.5 (VIN), U1.6 (EN), U1.7 (UVLO), U1.8 (PS), UNK2.2UH0.P$1 (1) |

## JP2 · Power rails

Shared contacts on GND, VCC.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.C (-), C3.C (-), JP4.2, Q1.S1 (S), Q1.S2 (S), Q2.S1 (S), Q2.S2 (S), Q3.S1 (S), Q3.S2 (S), Q4.S1 (S), Q4.S2 (S) and 12 more in the pin evidence |
| 2 | GND | C1.2, C2.C (-), C3.C (-), JP4.2, Q1.S1 (S), Q1.S2 (S), Q2.S1 (S), Q2.S2 (S), Q3.S1 (S), Q3.S2 (S), Q4.S1 (S), Q4.S2 (S) and 12 more in the pin evidence |
| 3 | GND | C1.2, C2.C (-), C3.C (-), JP4.2, Q1.S1 (S), Q1.S2 (S), Q2.S1 (S), Q2.S2 (S), Q3.S1 (S), Q3.S2 (S), Q4.S1 (S), Q4.S2 (S) and 12 more in the pin evidence |
| 4 | GND | C1.2, C2.C (-), C3.C (-), JP4.2, Q1.S1 (S), Q1.S2 (S), Q2.S1 (S), Q2.S2 (S), Q3.S1 (S), Q3.S2 (S), Q4.S1 (S), Q4.S2 (S) and 12 more in the pin evidence |
| 10 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 11 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 12 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 5 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 6 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 7 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 8 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |
| 9 | VCC | C2.A (+), R1.2, U1.2 (VOUT), U2.21 (VCC) |

## JP3 · Switched loads

Separate drain outputs from Q1 through Q4 reach this row.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | Net-(Q1A-D) | Q1.D1 (D), Q1.D1_2 (D1) |
| 11 | Net-(Q1B-D) | Q1.D2 (D), Q1.D2_2 (D1) |
| 10 | Net-(Q2A-D) | Q2.D1 (D), Q2.D1_2 (D1) |
| 9 | Net-(Q2B-D) | Q2.D2 (D), Q2.D2_2 (D1) |
| 8 | Net-(Q3A-D) | Q3.D1 (D), Q3.D1_2 (D1) |
| 7 | Net-(Q3B-D) | Q3.D2 (D), Q3.D2_2 (D1) |
| 6 | Net-(Q4A-D) | Q4.D1 (D), Q4.D1_2 (D1) |
| 5 | Net-(Q4B-D) | Q4.D2 (D), Q4.D2_2 (D1) |
| 1 | Net-(U2-10) | U2.13 (10) |
| 2 | Net-(U2-11) | U2.14 (11) |
| 3 | Net-(U2-12) | U2.15 (12) |
| 4 | Net-(U2-13) | U2.16 (13) |
