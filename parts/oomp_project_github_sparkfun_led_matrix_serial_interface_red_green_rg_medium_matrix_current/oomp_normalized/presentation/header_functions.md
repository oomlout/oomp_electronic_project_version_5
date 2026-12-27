# RG Medium Matrix · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Matrix SPI input

MOSI, SCK and CS reach IC3. Pins 5 and 6 carry VCC. MISO is on JP3.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CS | IC3.14 (PB2(SS/OC1B)), JP3.4 |
| 1 | GND | C3.2, C4.1, C5.2, C6.2, C7.C (-), C8.C (-), C9.C (-), IC1.8 (GND), IC2.8 (GND), IC3.21 (AGND), IC3.3 (GND), IC3.5 (GND) and 4 more in the pin evidence |
| 2 | MOSI | IC3.15 (PB3(MOSI/OC2)), U2.4 |
| 5 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF), IC3.4 (VCC) and 6 more in the pin evidence |
| 6 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF), IC3.4 (VCC) and 6 more in the pin evidence |
| 4 | SCK | IC3.17 (PB5(SCK)), JP3.3, U2.3 |

## JP3 · Matrix SPI return

MISO, SCK and CS reach IC3. Pins 1 and 2 carry VCC. MOSI is on JP4.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS | IC3.14 (PB2(SS/OC1B)), JP4.3 |
| 6 | GND | C3.2, C4.1, C5.2, C6.2, C7.C (-), C8.C (-), C9.C (-), IC1.8 (GND), IC2.8 (GND), IC3.21 (AGND), IC3.3 (GND), IC3.5 (GND) and 4 more in the pin evidence |
| 5 | MISO | IC3.16 (PB4(MISO)), U2.1 |
| 1 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF), IC3.4 (VCC) and 6 more in the pin evidence |
| 2 | VCC | C3.1, C4.2, C5.1, C6.1, C7.A (+), C8.A (+), C9.A (+), IC1.16 (VCC), IC2.16 (VCC), IC3.18 (AVCC), IC3.20 (AREF), IC3.4 (VCC) and 6 more in the pin evidence |
| 3 | SCK | IC3.17 (PB5(SCK)), JP4.4, U2.3 |

## JP1 · Green matrix lines

IC2 G1 to G8 and ULN1 ROW_1 to ROW_4 reach this row.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | G1 | IC2.15 (QA) |
| 6 | G2 | IC2.1 (QB) |
| 7 | G3 | IC2.2 (QC) |
| 8 | G4 | IC2.3 (QD) |
| 9 | G5 | IC2.4 (QE) |
| 10 | G6 | IC2.5 (QF) |
| 11 | G7 | IC2.6 (QG) |
| 12 | G8 | IC2.7 (QH) |
| 1 | ROW_1 | ULN1.18 |
| 2 | ROW_2 | ULN1.17 |
| 3 | ROW_3 | ULN1.16 |
| 4 | ROW_4 | ULN1.15 |

## JP2 · Red matrix lines

IC1 R1 to R8 and ULN1 ROW_5 to ROW_8 reach this row.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | R1 | IC1.15 (QA) |
| 7 | R2 | IC1.1 (QB) |
| 6 | R3 | IC1.2 (QC) |
| 5 | R4 | IC1.3 (QD) |
| 4 | R5 | IC1.4 (QE) |
| 3 | R6 | IC1.5 (QF) |
| 2 | R7 | IC1.6 (QG) |
| 1 | R8 | IC1.7 (QH) |
| 9 | ROW_5 | ULN1.14 |
| 10 | ROW_6 | ULN1.13 |
| 11 | ROW_7 | ULN1.12 |
| 12 | ROW_8 | ULN1.11 |
