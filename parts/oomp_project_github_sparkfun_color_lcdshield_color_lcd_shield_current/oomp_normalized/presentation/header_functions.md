# Color LCD Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## ANALOG0 · Analog row

A0 through A5 have no other terminal in this export.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | — |
| 2 | A1 | — |
| 3 | A2 | — |
| 4 | A3 | — |
| 5 | A4 | — |
| 6 | A5 | — |

## POWER0 · Shield supply

3.3V feeds the panel. 5V feeds the VLED converter. VIN and RESET have no peer.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | U$1.1 (VDIGITAL), U$1.6 (VDISPLAY) |
| 4 | 5V | R4.1, U1.6 (VCC) |
| 2 | GND | C1.2, C2.2, C3.C (-), DIGITAL_8_13.2, R1.1, R5.1, R7.1, R9.1, R11.1, S1.1, S1.2, S3.1 and 7 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.C (-), DIGITAL_8_13.2, R1.1, R5.1, R7.1, R9.1, R11.1, S1.1, S1.2, S3.1 and 7 more in the pin evidence |
| 6 | RESET | — |
| 1 | VIN | — |

## DIGITAL_0_7 · Switch row

D3, D4 and D5 can reach S4, S3 and S1 through SJ2, SJ1 and SJ3 respectively.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | — |
| 7 | D1 | — |
| 6 | D2 | — |
| 5 | D3 | SJ2.2 |
| 4 | D4 | SJ1.2 |
| 3 | D5 | SJ3.2 |
| 2 | D6 | — |
| 1 | D7 | — |

## DIGITAL_8_13 · Panel bus

D8, D9, D11 and D13 feed reset, select, data and clock dividers.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AREF | — |
| 8 | D8 | R8.2 |
| 7 | D9 | R6.2 |
| 6 | D10 | — |
| 5 | D11 | R10.2 |
| 4 | D12 | — |
| 3 | D13 | R12.2 |
| 2 | GND | C1.2, C2.2, C3.C (-), POWER0.2, POWER0.3, R1.1, R5.1, R7.1, R9.1, R11.1, S1.1, S1.2 and 8 more in the pin evidence |
