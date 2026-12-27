# TXB0104 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Logic translator A side

A1 through A4 expose the translator channels opposite B1 through B4.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, SJ1.2, U1.1 (VCCA) |
| 1 | GND | C1.2, C2.2, JP2.1, U1.7 (GND) |
| 6 | Net-(U1-A1) | U1.2 (A1) |
| 5 | Net-(U1-A2) | U1.3 (A2) |
| 4 | Net-(U1-A3) | U1.4 (A3) |
| 3 | Net-(U1-A4) | U1.5 (A4) |
| 7 | OE | JP2.7, SJ1.1, U1.8 (OE) |

## JP2 · Logic translator B side

B1 through B4 expose the translator channels opposite A1 through A4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C2.1, U1.14 (VCCB) |
| 6 | B1 | U1.13 (B1) |
| 5 | B2 | U1.12 (B2) |
| 4 | B3 | U1.11 (B3) |
| 3 | B4 | U1.10 (B4) |
| 1 | GND | C1.2, C2.2, JP1.1, U1.7 (GND) |
| 7 | OE | JP1.7, SJ1.1, U1.8 (OE) |
