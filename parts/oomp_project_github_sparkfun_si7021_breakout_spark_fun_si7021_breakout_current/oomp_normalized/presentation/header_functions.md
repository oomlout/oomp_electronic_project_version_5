# SparkFun Si7021 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to U1 SI7021 / R2 4.7K

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, SJ1.2, U1.VDD |
| 1 | GND | C2.2, U1.GND |
| 4 | SCL | R2.1, U1.SCK |
| 3 | SDA | R1.1, U1.DATA |
