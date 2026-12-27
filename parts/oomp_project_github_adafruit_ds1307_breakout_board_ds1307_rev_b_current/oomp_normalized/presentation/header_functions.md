# DS1307 Rev B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, SQW, VCC · connects to U1 DS1307 / R2 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | B1.-, C1.2, U1.4 (GND) |
| 2 | SCL | R2.2, U1.6 (SCL) |
| 3 | SDA | R1.1, U1.5 (SDA) |
| 1 | SQW | U1.7 (SQW/OUT) |
| 4 | VCC | C1.1, SJ1.2, SJ2.2, U1.8 (VCC) |
