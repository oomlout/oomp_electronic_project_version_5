# HIH6130 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 HIH6130 versus HIH6131 sensor

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes AL_H, AL_L, GND, SCL, SDA, VCC · connects to U1 HIH6131 / R1 2.2k

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | AL_H | U1.5 (AL_H) |
| 3 | AL_L | U1.6 (AL_L) |
| 6 | GND | C1.2, C2.2, U1.2 (GND) |
| 2 | SCL | R1.1, U1.3 (SCL) |
| 1 | SDA | R2.1, U1.4 (SDA) |
| 5 | VCC | C2.1, R1.2, R2.2, U1.8 (VDD) |
