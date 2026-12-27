# L6470 Auto Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Stepper status and control

BUSYN and FLAGN reach R1 and R2. RESETN and STCK reach U1.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BUSYN | JP4.2, R1.1, U1.22 (BUSYN/SYNC) |
| 3 | FLAGN | JP4.3, R2.1, U1.24 (FLAGN) |
| 5 | GND | C1.2, C2.C (-), C7.2, C8.C (-), JP1.2, JP1.9, JP2.2, JP2.9, JP4.5, JP5.2, R5.1, SJ2.P$1 and 2 more in the pin evidence |
| 1 | RESETN | JP4.1, U1.3 (STBYN/RESETN) |
| 6 | STCK | JP4.6, U1.25 (STCK) |
| 4 | unconnected-(JP3-Pad4) | — |

## JP4 · Stepper status and control

BUSYN and FLAGN reach R1 and R2. RESETN and STCK reach U1.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BUSYN | JP3.2, R1.1, U1.22 (BUSYN/SYNC) |
| 3 | FLAGN | JP3.3, R2.1, U1.24 (FLAGN) |
| 5 | GND | C1.2, C2.C (-), C7.2, C8.C (-), JP1.2, JP1.9, JP2.2, JP2.9, JP3.5, JP5.2, R5.1, SJ2.P$1 and 2 more in the pin evidence |
| 1 | RESETN | JP3.1, U1.3 (STBYN/RESETN) |
| 6 | STCK | JP3.6, U1.25 (STCK) |
| 4 | unconnected-(JP4-Pad4) | — |

## JP1 · Stepper SPI input

SDI, SCK and CSN reach U1 with OSCIN. D_RETURN depends on SJ3.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | JP2.1, JP2.10, SJ1.3 |
| 10 | 5V | JP2.1, JP2.10, SJ1.3 |
| 3 | CSN | JP2.3, U1.23 (CSN) |
| 4 | D_RETURN | JP2.4, SJ3.3 |
| 2 | GND | C1.2, C2.C (-), C7.2, C8.C (-), JP2.2, JP2.9, JP3.5, JP4.5, JP5.2, R5.1, SJ2.P$1, U1.21 (DGND) and 1 more in the pin evidence |
| 9 | GND | C1.2, C2.C (-), C7.2, C8.C (-), JP2.2, JP2.9, JP3.5, JP4.5, JP5.2, R5.1, SJ2.P$1, U1.21 (DGND) and 1 more in the pin evidence |
| 7 | OSCIN | U1.7 (OSCIN) |
| 8 | OSCIN | U1.7 (OSCIN) |
| 6 | SCK | JP2.6, U1.19 (CK) |
| 5 | SDI | U1.20 (SDI) |

## JP2 · Stepper SPI cascade

SCK, CSN and OSCOUT reach U1. SJ3 routes SDO to SDO_DOWNSTREAM or D_RETURN.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | JP1.1, JP1.10, SJ1.3 |
| 10 | 5V | JP1.1, JP1.10, SJ1.3 |
| 3 | CSN | JP1.3, U1.23 (CSN) |
| 4 | D_RETURN | JP1.4, SJ3.3 |
| 2 | GND | C1.2, C2.C (-), C7.2, C8.C (-), JP1.2, JP1.9, JP3.5, JP4.5, JP5.2, R5.1, SJ2.P$1, U1.21 (DGND) and 1 more in the pin evidence |
| 9 | GND | C1.2, C2.C (-), C7.2, C8.C (-), JP1.2, JP1.9, JP3.5, JP4.5, JP5.2, R5.1, SJ2.P$1, U1.21 (DGND) and 1 more in the pin evidence |
| 7 | OSCOUT | U1.8 (OSCOUT) |
| 8 | OSCOUT | U1.8 (OSCOUT) |
| 6 | SCK | JP1.6, U1.19 (CK) |
| 5 | SDO_DOWNSTREAM | SJ3.1 |
