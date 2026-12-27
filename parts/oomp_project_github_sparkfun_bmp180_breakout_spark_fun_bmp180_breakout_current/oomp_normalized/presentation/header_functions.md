# Spark Fun BMP180 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VDD, VDDIO · connects to U1 BMP180 / R2 4.7K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.C (-), U1.7 (GND) |
| 4 | SCL | R2.1, U1.5 (SCL) |
| 5 | SDA | R1.1, U1.6 (SDA) |
| 2 | VDD | C1.1, C3.A (+), SJ2.1, U1.2 (VDD) |
| 1 | VDDIO | C2.1, SJ1.2, SJ2.2, U1.3 (VDDIO) |
