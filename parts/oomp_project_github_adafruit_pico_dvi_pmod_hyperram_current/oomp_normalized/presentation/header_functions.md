# pmod hyperram · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · HyperRAM timing and control

CK and its complement, RWDS, CS and RST provide the signals for the data bus on J2.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | +3V3 | C1.1, C2.1, C3.1, J2.11, J2.12, R1.1, U1.D1, U1.B4, U1.E4 |
| 11 | +3V3 | C1.1, C2.1, C3.1, J2.11, J2.12, R1.1, U1.D1, U1.B4, U1.E4 |
| 10 | GND | C1.2, C2.2, C3.2, J2.9, J2.10, U1.C1, U1.B3, U1.E5 |
| 9 | GND | C1.2, C2.2, C3.2, J2.9, J2.10, U1.C1, U1.B3, U1.E5 |
| 1 | /~CS~ | R1.2, U1.A3 |
| 3 | /RWDS | U1.C3 |
| 5 | /CK | U1.B2 |
| 2 | /~RST~ | U1.A4 |
| 7 | /~CK~ | U1.B1 |
| 8 | Net-(J1-Pad8) | — |
| 6 | Net-(J1-Pad6) | — |
| 4 | Net-(J1-Pad4) | — |

## J2 · HyperRAM data bus

DQ0 through DQ7 carry the eight memory data bits alongside +3V3 and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +3V3 | C1.1, C2.1, C3.1, J1.12, J1.11, R1.1, U1.D1, U1.B4, U1.E4 |
| 12 | +3V3 | C1.1, C2.1, C3.1, J1.12, J1.11, R1.1, U1.D1, U1.B4, U1.E4 |
| 9 | GND | C1.2, C2.2, C3.2, J1.10, J1.9, U1.C1, U1.B3, U1.E5 |
| 10 | GND | C1.2, C2.2, C3.2, J1.10, J1.9, U1.C1, U1.B3, U1.E5 |
| 1 | /DQ0 | U1.D3 |
| 2 | /DQ4 | U1.D5 |
| 3 | /DQ1 | U1.D2 |
| 4 | /DQ5 | U1.E3 |
| 5 | /DQ2 | U1.C4 |
| 6 | /DQ6 | U1.E2 |
| 7 | /DQ3 | U1.D4 |
| 8 | /DQ7 | U1.E1 |
