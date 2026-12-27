# Spark Fun Simblee Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Serial program

DTR couples to reset. RXI uses R2 and TXO goes to U2. VIN feeds U1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C4.1 |
| 5 | GND | C1.2, C2.2, C3.2, JP4.1, R4.1, S1.3 (2), S2.3 (2), U1.2 (GND), U2.19 (GND), U2.30 (GND), U2.42 (GND), U2.43 (GND) and 3 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, JP4.1, R4.1, S1.3 (2), S2.3 (2), U1.2 (GND), U2.19 (GND), U2.30 (GND), U2.42 (GND), U2.43 (GND) and 3 more in the pin evidence |
| 3 | RXI | R2.2 |
| 2 | TXO | JP4.7, U2.23 (P0.01/AIN2) |
| 4 | VIN | C3.1, U1.1 (VIN), U1.3 (EN) |

## JP3 · Module I/O

AIN3 through AIN7 and GPIO reach U2. D2 and S2 share the first two analog pins.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | P0.02/AIN3 | D2.A, U2.24 (P0.02/AIN3) |
| 4 | P0.03/AIN4 | S2.1, U2.22 (P0.03/AIN4) |
| 3 | P0.04/AIN5 | U2.32 (P0.04/AIN5) |
| 2 | P0.05/AIN6 | U2.21 (P0.05/AIN6) |
| 1 | P0.06/AIN7 | U2.31 (P0.06/AREF1/AIN7) |
| 8 | P0.10 | U2.27 (P0.10) |
| 7 | P0.13 | U2.28 (P0.13) |
| 6 | P0.14 | U2.29 (P0.14) |
| 9 | P0.20 | U2.33 (P0.20) |
| 12 | P0.21 | U2.36 (P0.21) |
| 14 | P0.22 | U2.37 (P0.22) |
| 10 | P0.23 | U2.34 (P0.23) |
| 11 | P0.24 | U2.35 (P0.24) |
| 13 | P0.25 | U2.38 (P0.25) |
| 15 | P0.28 | U2.39 (P0.28) |
| 16 | P0.29 | U2.40 (P0.29) |

## JP4 · Radio control

RXI_PROTECTED, TXO, RESET and FACTORY reach U2 with GPIO contacts and 3.3V.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C2.1, D1.C, R1.2, U1.5 (VOUT), U2.7 (VDD) |
| 5 | FACTORY | U2.9 (FACTORY) |
| 1 | GND | C1.2, C2.2, C3.2, JP2.5 (CTS), JP2.6 (GND), R4.1, S1.3 (2), S2.3 (2), U1.2 (GND), U2.19 (GND), U2.30 (GND), U2.42 (GND) and 4 more in the pin evidence |
| 17 | P0.07 | U2.26 (P0.07) |
| 16 | P0.08 | U2.20 (P0.08) |
| 15 | P0.09 | U2.18 (P0.09) |
| 14 | P0.11 | U2.17 (P0.11) |
| 13 | P0.12 | U2.16 (P0.12) |
| 12 | P0.15 | U2.15 (P0.15) |
| 11 | P0.16 | U2.14 (P0.16) |
| 9 | P0.17 | U2.12 (P0.17) |
| 10 | P0.18 | U2.13 (P0.18) |
| 8 | P0.19 | U2.11 (P0.19) |
| 18 | P0.30 | U2.41 (P0.30) |
| 6 | RXI_PROTECTED | R2.1, U2.25 (P0.00/AREF0) |
| 7 | TXO | JP2.2 (RXI), U2.23 (P0.01/AIN2) |
| 2 | unconnected-(JP4-Pad2) | — |
| 4 | !RESET | R3.2, U2.8 (~{RESET}) |
