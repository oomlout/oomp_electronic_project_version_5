# Spark Fun APDS 9960 RGB and Gesture Sensor 2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, VCC, /VL, /SDA, /SCL, /INT · connects to U1 APDS-9960

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.C, C2.2, C3.2, U1.6 |
| 3 | VCC | C3.1, R1.2, R4.2, SJ1.2, SJ2.2, U1.8 |
| 1 | /VL | C1.A, C2.1, R4.1, SJ2.1, U1.5 |
| 4 | /SDA | R2.1, U1.1 |
| 5 | /SCL | R3.1, U1.7 |
| 6 | /INT | R1.1, U1.2 |
