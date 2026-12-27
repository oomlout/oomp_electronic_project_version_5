# APDS-9960 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K4 · Control and status

Use the control or status pins · Exposes GND, INT, V_LED · connects to U1 APDS-9960

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.2 (-), C3.1, C4.1, C5.1, K1.4 (GND), K1.5 (SHIELD), K2.1, K3.4 (GND), K3.5 (SHIELD), U1.6 (GND), U3.2 (GND) |
| 3 | INT | R1.1, U1.2 (INT) |
| 2 | V_LED | C3.2, JP3.2, U1.5 (LEDA) |

## K2 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, SCL5, SDA5 · connects to U2 NMOS-DUAL / R3 10k

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP1.2, JP4.2, JP5.1 |
| 1 | GND | C1.1, C2.2 (-), C3.1, C4.1, C5.1, K1.4 (GND), K1.5 (SHIELD), K3.4 (GND), K3.5 (SHIELD), K4.1, U1.6 (GND), U3.2 (GND) |
| 4 | SCL5 | R3.2, U2.3 (D1) |
| 3 | SDA5 | R4.1, U2.6 (D2) |
