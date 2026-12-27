# LTR-507ALS Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · Control and status

Use the control or status pins · Exposes GND, INT, VLED · connects to U2 LTR-507ALS-01

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C3.1, C4.1, JP3.3 (B), K2.4 (GND), K2.5 (SHIELD), K3.1, K4.4 (GND), K4.5 (SHIELD), U2.2 (AGND), U2.3 (LEDGND) and 1 more in the pin evidence |
| 3 | INT | R5.2, U2.6 (INT) |
| 2 | VLED | U2.5 (VLEDC) |

## K3 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, SCL5, SDA5 · connects to U1 NMOS-DUAL / R2 10k

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP1.2, JP4.2, JP5.1 |
| 1 | GND | C1.1, C2.1, C3.1, C4.1, JP3.3 (B), K1.1, K2.4 (GND), K2.5 (SHIELD), K4.4 (GND), K4.5 (SHIELD), U2.2 (AGND), U2.3 (LEDGND) and 1 more in the pin evidence |
| 4 | SCL5 | R2.2, U1.3 (D1) |
| 3 | SDA5 | R3.1, U1.6 (D2) |
