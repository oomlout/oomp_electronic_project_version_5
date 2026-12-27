# Spark Fun HMC5883 L Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to U1 HMC5883LSMD / R1 DNP

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, U1.11 (GND), U1.9 (GND) |
| 4 | SCL | R1.1, U1.1 (SCL) |
| 3 | SDA | R2.1, U1.16 (SDA) |
| 2 | VCC | C1.1, R1.2, R2.2, U1.13 (VDDIO), U1.2 (VDD), U1.4 (S1) |
