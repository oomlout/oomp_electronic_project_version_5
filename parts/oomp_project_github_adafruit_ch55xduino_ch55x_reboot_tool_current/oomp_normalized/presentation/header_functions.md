# ch55x Reboot Tool · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Port 1 and reset

P1.1, P1.4–7 and RST reach U2.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, IC1.2 (GND), IC2.2 (GND), IC3.3 (GND), J2.1, JP1.3, LED1.K, LED2.K, U2.14 (GND) and 5 more in the pin evidence |
| 2 | P1.1 | T2.3 (G), U2.9 (P1.1) |
| 3 | P1.4 | T3.3 (G), U2.2 (P1.4) |
| 4 | P1.5 | U2.3 (P1.5) |
| 5 | P1.6 | U2.4 (P1.6) |
| 6 | P1.7 | U2.5 (P1.7) |
| 7 | RST | U2.6 (RST) |

## J2 · Digital I/O

P3.0–4 reach U2. P3.3 also drives LED2.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, IC1.2 (GND), IC2.2 (GND), IC3.3 (GND), J1.1, JP1.3, LED1.K, LED2.K, U2.14 (GND) and 5 more in the pin evidence |
| 3 | P3.0 | JP1.1, U2.8 (P3.0) |
| 4 | P3.1 | JP1.2, U2.7 (P3.1) |
| 5 | P3.2 | C4.1, R4.2, U2.1 (P3.2) |
| 6 | P3.3 | IC1.6 (~{A}/B), IC2.6 (~{A}/B), R3.1, U2.10 (P3.3) |
| 7 | P3.4 | T1.3 (G), U2.11 (P3.4) |
| 2 | VCC | C1.1, F1.2, R2.1, S1.B2 (2), U2.15 (VCC) |

## JP1 · Digital I/O

P3.0 and P3.1 reach U2 alongside ground.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, IC1.2 (GND), IC2.2 (GND), IC3.3 (GND), J1.1, J2.1, LED1.K, LED2.K, U2.14 (GND) and 5 more in the pin evidence |
| 1 | P3.0 | J2.3, U2.8 (P3.0) |
| 2 | P3.1 | J2.4, U2.7 (P3.1) |
