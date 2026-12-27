# BMP085 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes EOC, GND, SCL, SDA, VCC, XCLR · connects to U1 BMP085 / R2 4.7k

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | EOC | U1.2 (EOC) |
| 2 | GND | C1.2, C2.2, U1.1 (GND) |
| 5 | SCL | R2.1, U1.6 (SCL) |
| 6 | SDA | R1.1, U1.7 (SDA) |
| 1 | VCC | C1.1, C2.1, SJ1.2, U1.3 (VDDA), U1.4 (VDDD) |
| 4 | XCLR | U1.8 (XCLR) |
