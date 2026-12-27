# Adafruit TXB0104 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Logic translator B side

B1 through B4 expose the translator channels opposite A1 through A4.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | B1 | U2.13 (B1) |
| 3 | B2 | U2.12 (B2) |
| 4 | B3 | U2.11 (B3) |
| 5 | B4 | U2.10 (B4) |
| 6 | GND | C1.2, C2.2, U2.7 (GND) |
| 1 | VHIGH | C2.1, U2.14 (VCCB) |

## JP4 · Logic translator A side

A1 through A4 expose the translator channels opposite B1 through B4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A1 | U2.2 (A1) |
| 4 | A2 | U2.3 (A2) |
| 3 | A3 | U2.4 (A3) |
| 2 | A4 | U2.5 (A4) |
| 1 | OE | R1.1, U2.8 (OE) |
| 6 | VLOW | C1.1, R1.2, U2.1 (VCCA) |
