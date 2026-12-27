# BMP388 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K3 · Pressure interrupt

U1 pin 7 INT reaches K3 and R6 to 3V3.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | R6.1, U1.7 (INT) |

## K2 · Translated pressure bus

SCL5 and SDA5 reach U2. JP1 and JP3 select pull-ups on opposite sides. K1 and K4 use the 3V3 side.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.1, C2.1, C3.1, C4.1, K1.4 (GND), K1.5 (SHIELD), K4.4 (GND), K4.5 (SHIELD), R3.1, U1.3 (VSS), U1.8 (VSS), U1.9 (VSS) and 1 more in the pin evidence |
| 1 | SCL5 | R2.2, U2.3 (D1) |
| 2 | SDA5 | R4.1, U2.6 (D2) |
| 3 | VCC | JP1.2, JP4.2, JP5.1 |
