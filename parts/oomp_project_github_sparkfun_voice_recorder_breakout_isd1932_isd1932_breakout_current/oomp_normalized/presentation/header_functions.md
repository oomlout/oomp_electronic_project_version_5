# ISD1932 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Supply

5V and ground feed U1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C1.1, C2.1, C3.1, C4.A (+), C5.A (+), C6.A (+), LED1.A, R2.2, S1.3 (S), U1.14 (VCCP), U1.21 (VCCA), U1.28 (VCCD) |
| 1 | GND | C1.2, C2.2, C3.2, C4.C (-), C5.C (-), C6.C (-), C7.C (-), C10.2, S1.1 (O), U1.1 (VSSD), U1.12 (VSSP2), U1.16 (VSSP1) and 1 more in the pin evidence |

## JP5 · Speaker output

SP+ and SP- share U1 and U3.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SP+ | U1.15 (SP+), U3.RING, U3.TIP |
| 2 | SP- | U1.13 (SP-), U3.SLEEVE |

## JP8 · Clock and LED

XCLK and LED go to U1. LED also reaches R4.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LED | R1.1, R4.1, U1.22 (_LED) |
| 2 | XCLK | U1.25 (XCLK/FMC3) |

## JP9 · Record control

REC, FT, FMC1, FMC2, AGC and ROSC reach U1. C7 shunts AGC.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AGC | C7.A (+), U1.17 (AGC) |
| 6 | FMC1 | U1.6 (_PLAYL/FMC1) |
| 5 | FMC2 | U1.23 (_PLAYE/FMC2) |
| 1 | FT | U1.26 (_FT) |
| 4 | REC | U1.24 (_REC) |
| 3 | ROSC | U1.20 (ROSC) |

## JP7 · Address inputs

S0 to S3 and E0 to E3 connect directly to U1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | E0 | U1.7 (E0/_M5) |
| 7 | E1 | U1.9 (E1/_M6) |
| 6 | E2 | U1.10 (E2/_M7) |
| 5 | E3 | U1.11 (E3/_M8) |
| 4 | S0 | U1.2 (S0/_M1) |
| 3 | S1 | U1.3 (S1/_M2) |
| 2 | S2 | U1.4 (S2/_M3) |
| 1 | S3 | U1.5 (S3/_M4) |
