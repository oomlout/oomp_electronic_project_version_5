# Spark Fun Infrared Proximity Breakout VCNL4000 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, IR+, SCL, SDA · connects to U1 VCNL4000

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C3.A (+), U1.7 (VDD) |
| 4 | GND | C1.2, C2.2, C3.C (-), U1.12 (GND), U1.6 (GND) |
| 1 | IR+ | C2.1, U1.1 (IR+) |
| 3 | SCL | U1.5 (SCL) |
| 2 | SDA | U1.4 (SDA) |
