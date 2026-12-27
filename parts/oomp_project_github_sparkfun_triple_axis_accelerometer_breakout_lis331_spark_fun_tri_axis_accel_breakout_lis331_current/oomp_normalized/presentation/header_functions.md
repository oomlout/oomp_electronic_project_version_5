# Spark Fun Tri Axis Accel Breakout LIS331 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CS, GND, INT1, INT2, SA0, SCL, SDA and more · connects to U1 LIS331

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CS | U1.8 (CS) |
| 1 | GND | C1.C (-), C2.2, U1.10 (GNDR), U1.12 (GND), U1.13 (GND), U1.16 (GND), U1.5 (GND) |
| 3 | INT1 | U1.11 (INT1) |
| 2 | INT2 | U1.9 (INT2) |
| 6 | SA0 | U1.7 (SA0/SDO) |
| 5 | SCL | U1.4 (SCL/SPC) |
| 4 | SDA | U1.6 (SDA/SDI) |
| 8 | VCC | C1.A (+), C2.1, U1.1 (VDDIO), U1.14 (VDD), U1.15 (VDDR) |
