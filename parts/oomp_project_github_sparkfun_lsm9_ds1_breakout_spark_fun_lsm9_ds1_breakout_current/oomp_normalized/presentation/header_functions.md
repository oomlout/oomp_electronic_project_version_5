# Spark Fun LSM9 DS1 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VDD · connects to U1 LSM9DS1 / R6 10K

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.14 (RES), U1.15 (RES), U1.16 (RES), U1.17 (RES), U1.18 (RES), U1.19 (GND), U1.20 (GND) |
| 4 | SCL | R6.1, U1.2 (SCL/SPC) |
| 3 | SDA | R5.1, U1.4 (SDA/SDI/SDO) |
| 2 | VDD | C2.1, C3.1, C4.1, SJ1.2, SJ2.2, SJ3.2, U1.1 (VDDIO), U1.22 (VDD), U1.23 (VDD), U1.3 (VDDIO) |

## JP2 · Control and status

Use the control or status pins · Exposes CS_A/G, CS_M, DEN_A/G, DRDY_M, INT1_A/G, INT2_A/G, INT_M and more · connects to U1 LSM9DS1

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CS_A/G | R1.1, U1.7 (CS_A/G) |
| 4 | CS_M | R2.1, U1.8 (CS_M) |
| 9 | DEN_A/G | U1.13 (DEN_A/G) |
| 5 | DRDY_M | U1.9 (DRDY_M) |
| 7 | INT1_A/G | U1.11 (INT1_A/G) |
| 8 | INT2_A/G | U1.12 (INT2_A/G) |
| 6 | INT_M | U1.10 (INT_M) |
| 1 | SDO_A/G | R3.1, U1.5 (SDO_A/G) |
| 2 | SDO_M | R4.1, U1.6 (SDO_M) |
