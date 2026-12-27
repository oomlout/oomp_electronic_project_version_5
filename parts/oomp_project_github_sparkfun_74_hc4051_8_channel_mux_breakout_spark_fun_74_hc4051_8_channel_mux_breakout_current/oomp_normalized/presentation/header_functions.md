# Spark Fun 74 HC4051 8 Channel Mux Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Multiplexer common and select

Z is the common signal. S0, S1, S2 and E provide channel selection and enable.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, J1.9, JP1.1, R1.2, U1.8 (GND) |
| 4 | S0 | U1.11 (S0) |
| 3 | S1 | U1.10 (S1) |
| 2 | S2 | U1.9 (S2) |
| 7 | VCC | C1.1, J1.10, U1.16 (VCC), U1.EP (VCC) |
| 8 | VEE | J1.11, JP1.2, U1.7 (VEE) |
| 5 | Z | U1.3 (Z) |
| 1 | ~{E} | R1.1, U1.6 (~{E}) |

## J1 · Multiplexer channels

Y0 through Y7 expose eight selectable channels on the 74HC4051.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | GND | C1.2, J2.6, JP1.1, R1.2, U1.8 (GND) |
| 10 | VCC | C1.1, J2.7, U1.16 (VCC), U1.EP (VCC) |
| 11 | VEE | J2.8, JP1.2, U1.7 (VEE) |
| 8 | Y0 | U1.13 (Y0) |
| 7 | Y1 | U1.14 (Y1) |
| 6 | Y2 | U1.15 (Y2) |
| 5 | Y3 | U1.12 (Y3) |
| 4 | Y4 | U1.1 (Y4) |
| 3 | Y5 | U1.5 (Y5) |
| 2 | Y6 | U1.2 (Y6) |
| 1 | Y7 | U1.4 (Y7) |
