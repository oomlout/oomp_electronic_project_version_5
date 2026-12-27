# Adafruit L3 GD20 H Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Motion interface

Q1 and Q2 translate clock and data. D1 couples CS. SDO/SAO, INT1 and DRDY/INT2 run directly.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | +3V3 | C3.2, C4.2, IC1.5 (VOUT), IC2.1 (VDDIO), IC2.15 (RSVRD6(VDD)), IC2.16 (VDD), Q1.1 (G), Q2.1 (G), R4.1, R5.2, R6.1, R7.1 |
| 9 | +5V | C5.2, IC1.1 (VIN), IC1.3 (EN), R2.2, R3.1 |
| 5 | DRDY/INT2 | IC2.6 (DRDY/INT2) |
| 7 | GND | C1.1, C3.1, C4.1, C5.1, IC1.2 (GND), IC2.10 (RSVRD3(GND)), IC2.11 (RSVRD4(GND)), IC2.12 (GND), IC2.13 (GND), IC2.8 (DEN), IC2.9 (RSVRD2(GND)) |
| 6 | INT1 | IC2.7 (INT1) |
| 1 | SCL/SPC_5.0V | Q1.3 (D), R2.1 |
| 2 | SDA/SDI/SDO_5.0V | Q2.3 (D), R3.2 |
| 3 | SDO/SAO | IC2.4 (SDO/SAO), R7.2 |
| 4 | CS_5.0V | D1.C |
