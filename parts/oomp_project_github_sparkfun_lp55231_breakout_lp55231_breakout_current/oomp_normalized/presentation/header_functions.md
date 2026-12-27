# LP55231 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · LED controller

SCL and SDA reach U1. EN, INT, TRIG, VCC and VOUT also appear.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | EN | R1.1, U1.5 (EN) |
| 1 | GND | C1.2, C4.2, J2.2, J3.2, J4.2, JP1.3, JP2.3, JP4.1, JP5.1, JP6.1, R3.2, U1.4 (GND) and 2 more in the pin evidence |
| 6 | INT | R2.1, U1.7 (~{INT}) |
| 4 | SCL | R4.1, U1.9 (SCL) |
| 3 | SDA | R5.1, U1.8 (SDA) |
| 7 | TRIG | R3.1, U1.10 (~{TRIG}) |
| 2 | VCC | C1.1, JP1.1, JP2.1, JP3.2, R1.2, R2.2, U1.3 (VDD) |
| 8 | VOUT | C4.1, U1.22 (VOUT) |

## J2 · RGB output 1

R, G and B share LED1. Pin 2 returns ground directly.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header/led`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | B1 | LED1.3 (BLU-A), U1.18 (B1/D2) |
| 3 | G1 | LED1.1 (GRN-A), U1.19 (G1/D1) |
| 2 | GND | C1.2, C4.2, J1.1, J3.2, J4.2, JP1.3, JP2.3, JP4.1, JP5.1, JP6.1, R3.2, U1.4 (GND) and 2 more in the pin evidence |
| 1 | R1 | LED1.2 (RED-A), U1.13 (R1/D7) |

## J3 · RGB output 2

R, G and B share LED2. Pin 2 returns ground directly.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header/led`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | B2 | LED2.3 (BLU-A), U1.16 (B2/D4) |
| 3 | G2 | LED2.1 (GRN-A), U1.17 (G2/D3) |
| 2 | GND | C1.2, C4.2, J1.1, J2.2, J4.2, JP1.3, JP2.3, JP4.1, JP5.1, JP6.1, R3.2, U1.4 (GND) and 2 more in the pin evidence |
| 1 | R2 | LED2.2 (RED-A), U1.12 (R2/D8) |

## J4 · RGB output 3

R, G and B share LED3. Pin 2 returns ground directly.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header/led`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | B3 | LED3.3 (BLU-A), U1.14 (B3/D6) |
| 3 | G3 | LED3.1 (GRN-A), U1.15 (G3/D5) |
| 2 | GND | C1.2, C4.2, J1.1, J2.2, J3.2, JP1.3, JP2.3, JP4.1, JP5.1, JP6.1, R3.2, U1.4 (GND) and 2 more in the pin evidence |
| 1 | R3 | LED3.2 (RED-A), U1.11 (R3/D9) |
