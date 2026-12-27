# Adafruit TXB0108 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Logic translator B side

U1 B1 through B8 expose eight translated lines alongside VCCB and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, U1.11 (GND) |
| 2 | Net-(U1-B1) | U1.20 (B1) |
| 3 | Net-(U1-B2) | U1.18 (B2) |
| 4 | Net-(U1-B3) | U1.17 (B3) |
| 5 | Net-(U1-B4) | U1.16 (B4) |
| 6 | Net-(U1-B5) | U1.15 (B5) |
| 7 | Net-(U1-B6) | U1.14 (B6) |
| 8 | Net-(U1-B7) | U1.13 (B7) |
| 9 | Net-(U1-B8) | U1.12 (B8) |
| 1 | Net-(U1-VCCB) | C2.1, U1.19 (VCCB) |

## JP2 · Logic translator A side

U1 A1 through A8 expose eight logic channels with OE and VCCA.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | Net-(U1-A1) | U1.1 (A1) |
| 8 | Net-(U1-A2) | U1.3 (A2) |
| 7 | Net-(U1-A3) | U1.4 (A3) |
| 6 | Net-(U1-A4) | U1.5 (A4) |
| 5 | Net-(U1-A5) | U1.6 (A5) |
| 4 | Net-(U1-A6) | U1.7 (A6) |
| 3 | Net-(U1-A7) | U1.8 (A7) |
| 2 | Net-(U1-A8) | U1.9 (A8) |
| 1 | Net-(U1-OE) | R1.1, U1.10 (OE) |
| 10 | Net-(U1-VCCA) | C1.1, R1.2, U1.2 (VCCA) |
