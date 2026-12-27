# ADXL345 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CS, GND, INT1, INT2, SCL, SDA, SDO and more · connects to U2 ADXL345PATRICK

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CS | U2.7 (CS) |
| 1 | GND | C1.2, C2.C (-), CIO0.2, U2.2 (GND), U2.4 (GND), U2.5 (GND) |
| 4 | INT1 | U2.8 (INT1) |
| 5 | INT2 | U2.9 (INT2) |
| 8 | SCL | U2.14 (SCL) |
| 7 | SDA | U2.13 (SDA) |
| 6 | SDO | U2.12 (SDO) |
| 2 | VCC | C1.1, C2.A (+), CIO0.1, U2.1 (VDD), U2.6 (VSS) |
