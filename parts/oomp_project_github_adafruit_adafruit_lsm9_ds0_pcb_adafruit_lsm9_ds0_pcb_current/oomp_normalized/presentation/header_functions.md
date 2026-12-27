# Adafruit LSM9 DS0 PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control and status

Use the control or status pins · Exposes DEN_5V, DRDY_G, INT1_XM, INT2_XM, INT_G · connects to U1 LSM9DS0TR

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DEN_5V | D3.C |
| 4 | DRDY_G | U1.12 (DRDY_G) |
| 3 | INT1_XM | U1.13 (INT1_XM) |
| 2 | INT2_XM | U1.14 (INT2_XM) |
| 5 | INT_G | U1.11 (INT_G) |

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes CS_G_5V, CS_XM_5V, GND, SCL_5V, SDA_5V, SDO_G, SDO_XM and more · connects to U1 LSM9DS0TR / Q2 BSS138

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS_G_5V | D2.C |
| 3 | CS_XM_5V | D1.C |
| 7 | GND | C1.2, C2.2, C4.2, U1.2 (RESERVED(GND)), U1.3 (RESERVED(GND)), U1.4 (RESERVED(GND)), U1.5 (GND), U1.6 (GND), U2.2 (GND) |
| 6 | SCL_5V | Q2.3 (D), R4.1 |
| 5 | SDA_5V | Q1.3 (D), R2.1 |
| 2 | SDO_G | R9.2, U1.22 (SDO_G/SA0_G) |
| 1 | SDO_XM | R10.2, U1.23 (SDO_XM/SA0_XM) |
| 8 | VDD | C1.1, Q1.1 (G), Q2.1 (G), R1.2, R3.2, R5.2, R7.1, R8.1, R9.1, R10.1, U1.15 (VDD), U1.16 (VDD) and 3 more in the pin evidence |
| 9 | VIN | C2.1, R2.2, R4.2, U2.1 (IN), U2.3 (EN) |
