# Spark Fun Pro Driver TC78 H670 FTG · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Raw input

RAW reaches D1 and its bypass link.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.-, C3.2, C4.2, D2.C, J1.GND (GNDBREAK), J1.P$4 (GND), J2.1, J4.4, J6.10, R2.1, R3.P$1 (1) and 8 more in the pin evidence |
| 2 | RAW | D1.A, D1BP0.1, J1.VIN0 (PWR), J2.2 |

## J6 · Driver settings

MODE0–3, EN, STBY and ERR accompany the VREF adjustment node.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP4.2, R4.1, R6.2, R7.2, R8.2, R9.2, R10.2, U2.2 (OUT), U2.4 (OUT) |
| 7 | EN | J4.1, S1.1 (O) |
| 10 | GND | C1.2, C2.-, C3.2, C4.2, D2.C, J1.GND (GNDBREAK), J1.P$4 (GND), J2.1, J3.1, J4.4, R2.1, R3.P$1 (1) and 8 more in the pin evidence |
| 6 | MODE0 | J5.4, R10.1, U1.14 (MODE0/UP-DW/S_DATA) |
| 5 | MODE1 | J5.3, R9.1, U1.15 (MODE1/SET_EN/LATCH) |
| 4 | MODE2 | J5.2, R8.1, U1.16 (MODE2/CLK/S_CLK) |
| 3 | MODE3 | J5.1, R7.1, U1.1 (MODE3/CW-CCW) |
| 1 | VREF | C4.1, U1.10 (VREF), VR1.2 (WIPER) |
| 8 | ~{ERR} | C1.1, J4.2, R1.2, U1.13 (EN/ERR) |
| 9 | ~{STBY} | J4.3, R12.1, U1.12 (STBY) |

## J8 · Motor outputs

OUT_A± and OUT_B± reach separate winding pairs.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | OUT_A+ | J7.4, U1.5 (OUT_A+) |
| 3 | OUT_A- | J7.3, U1.6 (OUT_A-) |
| 1 | OUT_B+ | J7.1, U1.8 (OUT_B+) |
| 2 | OUT_B- | J7.2, U1.7 (OUT_B-) |
