# Spark Fun lsm9ds0 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CS_G, CS_XM, DEN_G, DRDY_G, GND, INT1_XM, INT2_XM and more · connects to U1 LSM9DS0 / R2 10k

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | CS_G | R3.1, U1.19 (CS(G)) |
| 12 | CS_XM | R4.1, U1.20 (CS(XM)) |
| 5 | DEN_G | U1.10 (DEN(G)) |
| 3 | DRDY_G | U1.12 (DRDY(G)) |
| 6 | GND | C1.2, C3.C (-), C4.2, U1.2 (GND), U1.3 (GND), U1.4 (GND), U1.5 (GND), U1.6 (GND) |
| 2 | INT1_XM | U1.13 (INT1(XM)) |
| 1 | INT2_XM | U1.14 (INT2(XM)) |
| 4 | INT_G | U1.11 (INT(G)) |
| 9 | SCL | R2.1, U1.21 (SCL) |
| 8 | SDA | R1.1, U1.24 (SDA) |
| 11 | SDO_G | R6.1, U1.22 (SDO(G)) |
| 10 | SDO_XM | R5.1, U1.23 (SDO(XM)) |
| 7 | VCC | C3.A (+), C4.1, SJ1.2, SJ2.2, SJ3.2, U1.15 (VDD), U1.16 (VDD), U1.17 (VDD), U1.18 (VDD_IO) |
