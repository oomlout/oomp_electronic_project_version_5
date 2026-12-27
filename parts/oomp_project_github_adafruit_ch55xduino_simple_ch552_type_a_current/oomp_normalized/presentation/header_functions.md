# simple CH552 type A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Port 1 and reset

P1.1, P1.4–7 and RST reach U2.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, J2.1, J4.GND1 (GND), LED1.K, LED2.K, U2.14 (GND) |
| 2 | P1.1 | U2.9 (P1.1) |
| 3 | P1.4 | U2.2 (P1.4) |
| 4 | P1.5 | U2.3 (P1.5) |
| 5 | P1.6 | U2.4 (P1.6) |
| 6 | P1.7 | U2.5 (P1.7) |
| 7 | RST | U2.6 (RST) |

## J2 · Digital I/O

P3.0–4 reach U2. P3.3 also drives LED2.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C1.1, F1.1, F1.2, J4.VBUS1 (VBUS), R2.1, S1.B2 (2), U2.15 (VCC) |
| 1 | GND | C1.2, C2.2, J1.1, J4.GND1 (GND), LED1.K, LED2.K, U2.14 (GND) |
| 3 | P3.0 | U2.8 (P3.0) |
| 4 | P3.1 | U2.7 (P3.1) |
| 5 | P3.2 | U2.1 (P3.2) |
| 6 | P3.3 | R3.1, U2.10 (P3.3) |
| 7 | P3.4 | U2.11 (P3.4) |
