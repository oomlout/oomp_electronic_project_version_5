# Spark Fun Blackberry Trackballer Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Trackball switch

BTN reaches the button and R5 to VCC. The other contacts supply VCC and GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BTN | R5.2, S1.1 (2) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, D1.C, D2.C, D3.C, D4.C, S1.2 (1), U1.2 (GND), U2.2 (GND), U3.2 (GND) and 1 more in the pin evidence |
| 1 | VCC | C1.1, C2.1, C3.1, C4.1, R5.1, R6.1, R7.1, R8.1, R9.1, U1.4 (VCC), U2.4 (VCC), U3.4 (VCC) and 1 more in the pin evidence |

## JP2 · Lighting control

BLU, RED, GRN and WHT each feed one LED through 180 ohms.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BLU | R4.1 |
| 3 | GRN | R2.1 |
| 2 | RED | R3.1 |
| 4 | WHT | R1.1 |

## JP3 · Direction outputs

UP, DWN, LFT and RHT come from U1 through U4 respectively.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DWN | R7.2, U2.5 (OUT) |
| 3 | LFT | R8.2, U3.5 (OUT) |
| 4 | RHT | R9.2, U4.5 (OUT) |
| 1 | UP | R6.2, U1.5 (OUT) |
