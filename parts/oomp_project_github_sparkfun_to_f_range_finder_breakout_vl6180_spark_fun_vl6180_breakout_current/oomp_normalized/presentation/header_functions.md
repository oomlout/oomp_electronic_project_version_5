# Spark Fun VL6180 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 2.8V, GND, GPIO0, GPIO1, SCL, SDA · connects to U1 VL6180 / R2 2.2k

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2.8V | C1.1, C2.1, R1.2, R4.2, SJ1.2, U1.10 (AVDD), U1.8 (AVDD_VCSEL) |
| 1 | GND | C1.2, C2.2, U1.12 (GND), U1.9 (AVSS_VCSEL) |
| 5 | GPIO0 | R1.1, U1.4 (GPIO0) |
| 6 | GPIO1 | R4.1, U1.1 (GPIO1) |
| 4 | SCL | R2.1, U1.5 (SCL) |
| 3 | SDA | R3.1, U1.6 (SDA) |
