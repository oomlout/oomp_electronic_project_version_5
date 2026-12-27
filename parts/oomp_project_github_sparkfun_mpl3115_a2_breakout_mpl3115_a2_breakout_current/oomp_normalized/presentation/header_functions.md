# MPL3115 A2 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT1, INT2, SCL, SDA, VCC · connects to U1 MPL3115A2LGA8 / R1 1k

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.C (-), C3.2, C4.2, U1.3 (GND) |
| 2 | INT1 | U1.6 (INT1) |
| 1 | INT2 | U1.5 (INT2) |
| 4 | SCL | R1.1, U1.8 (SCL) |
| 3 | SDA | R2.1, U1.7 (SDA) |
| 5 | VCC | C1.1, C2.A (+), C4.1, R1.2, R2.2, U1.1 (VDD), U1.4 (VDDIO) |
