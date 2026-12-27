# TXS0108 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Logic translator B side

U1 B1 through B8 expose eight translated lines alongside VCCB and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | B1 | U1.20 (B1) |
| 7 | B2 | U1.18 (B2) |
| 6 | B3 | U1.17 (B3) |
| 5 | B4 | U1.16 (B4) |
| 4 | B5 | U1.15 (B5) |
| 3 | B6 | U1.14 (B6) |
| 2 | B7 | U1.13 (B7) |
| 1 | B8 | U1.12 (B8) |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, J1.11, R1.1, U1.11 (GND), U1.EPAD |
| 9 | VCCB | C2.1, C4.1, U1.19 (VCCB) |

## J1 · Logic translator A side

U1 A1 through A8 expose eight logic channels with OE and VCCA.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | A1 | U1.1 (A1) |
| 8 | A2 | U1.3 (A2) |
| 7 | A3 | U1.4 (A3) |
| 6 | A4 | U1.5 (A4) |
| 5 | A5 | U1.6 (A5) |
| 4 | A6 | U1.7 (A6) |
| 3 | A7 | U1.8 (A7) |
| 2 | A8 | U1.9 (A8) |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, J2.10, R1.1, U1.11 (GND), U1.EPAD |
| 1 | OE | R1.2, U1.10 (OE) |
| 10 | VCCA | C1.1, C3.1, U1.2 (VCCA) |
