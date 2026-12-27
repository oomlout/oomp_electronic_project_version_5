# Spark Fun TSL2561 Sensor Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA · connects to U1 TSL2561FN / R2 4.7K

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, R1.2, R4.2, SJ1.2, U1.1 (VDD) |
| 3 | GND | C1.2, SJ2.3, U1.3 (GND) |
| 5 | INT | R4.1, U1.5 (INT) |
| 2 | SCL | R2.1, U1.4 (SCL) |
| 1 | SDA | R3.1, U1.6 (SDA) |
