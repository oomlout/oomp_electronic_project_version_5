# Spark Fun T5403 Barometer Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Device identity disagreement T5403 / T5400

## JP1 · I²C access + SPI access

Exposes EOC, GND, MISO, SCL/SCLK, SDA/MOSI, SEL, VCC and more · connects to U1 T5400 / R1 4.7k

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | EOC | U1.4 (EOC) |
| 1 | GND | C1.2, U1.3 (GND) |
| 5 | MISO | U1.6 (MISO) |
| 3 | SCL/SCLK | R1.1, U1.8 (SCL/SCLK) |
| 4 | SDA/MOSI | R2.1, U1.7 (SDA/MOSI) |
| 7 | SEL | R4.1, U1.2 (SEL) |
| 2 | VCC | C1.1, R3.2, R4.2, SJ2.2, U1.1 (VDD) |
| 6 | ~{RST}/&SS | R3.1, U1.5 (~{RST}/&SS) |
