# Spark Fun HMC6343 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to U1 HMC6343A / R1 10K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, SJ1.2, U1.11 (VDD), U1.21 (VDD), U1.3 (VDD) |
| 1 | GND | C1.2, C2.2, U1.25 (GND), U1.29 (GND) |
| 4 | SCL | R1.1, U1.32 (SCL) |
| 3 | SDA | R2.1, U1.36 (SDA) |
