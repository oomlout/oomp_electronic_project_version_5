# Spark Fun APDS 9960 RGB and Gesture Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC, VL · connects to U1 APDS-9960 / R3 4.7k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.C (-), C2.2, C3.2, U1.6 (GND) |
| 6 | INT | R1.1, U1.2 (INT) |
| 5 | SCL | R3.1, U1.7 (SCL) |
| 4 | SDA | R2.1, U1.1 (SDA) |
| 3 | VCC | C3.1, R1.2, R4.2, SJ1.2, SJ2.2, U1.8 (VDD) |
| 1 | VL | C1.A (+), C2.1, R4.1, SJ2.1, U1.5 (LEDA) |
