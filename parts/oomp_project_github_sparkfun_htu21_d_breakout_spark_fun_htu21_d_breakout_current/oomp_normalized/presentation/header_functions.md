# Spark Fun HTU21 D Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to U1 HTU21D / R2 4.7k

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, SJ1.2, U1.VDD |
| 2 | GND | C1.2, U1.7 (GND), U1.GND |
| 4 | SCL | R2.1, U1.SCK |
| 3 | SDA | R1.1, U1.DATA |
