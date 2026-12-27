# LSM9DS1TR IMU · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K3 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, SCL5, SDA5 · connects to U1 NMOS-DUAL / R2 10k

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP1.2, JP4.1, JP6.2 |
| 1 | GND | C1.1, C2.2, C3.2, C4.2, C5.1, C6.1, C7.1, K2.4 (GND), K2.5 (SHIELD), K4.4 (GND), K4.5 (SHIELD), U2.14 (RES) and 7 more in the pin evidence |
| 4 | SCL5 | R2.2, U1.3 (D1) |
| 3 | SDA5 | R3.1, U1.6 (D2) |

## K1 · Control and status

Use the control or status pins · Exposes CS_AG, CS_M, DEN_AG, DRDY_M, INT1_AG, INT2_AG, INT_M and more · connects to U2 LSM9DS1TR

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CS_AG | R7.1, U2.7 (CS_AG) |
| 4 | CS_M | R8.1, U2.8 (CS_M) |
| 9 | DEN_AG | U2.13 (DEN_AG) |
| 5 | DRDY_M | U2.9 (DRDY_M) |
| 7 | INT1_AG | U2.11 (INT1_AG) |
| 8 | INT2_AG | U2.12 (INT2_AG) |
| 6 | INT_M | U2.10 (INT_M) |
| 1 | SDO_AG | R5.1, U2.5 (SDO_AG) |
| 2 | SDO_M | R6.1, U2.6 (SDO_M) |
