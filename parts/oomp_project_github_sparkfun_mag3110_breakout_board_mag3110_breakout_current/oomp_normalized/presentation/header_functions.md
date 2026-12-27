# MAG3110 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC · connects to U1 MAG31101:1 / R2 4.7k

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.10 (GND), U1.5 (GND) |
| 5 | INT | U1.9 (INT1) |
| 4 | SCL | R2.1, U1.7 (SCL) |
| 3 | SDA | R1.1, U1.6 (SDA) |
| 2 | VCC | C3.1, C4.1, C5.1, SJ1.2, U1.2 (VDD), U1.8 (VDDIO) |
