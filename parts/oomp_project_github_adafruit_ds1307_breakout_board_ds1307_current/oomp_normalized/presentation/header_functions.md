# DS1307 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, SQW, VCC · connects to IC3 DS1307 / R2 2.2K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | BAT0.-, C1.2, IC3.4 (GND) |
| 2 | SCL | IC3.6 (SCL), R2.2 |
| 3 | SDA | IC3.5 (SDA), R1.1 |
| 1 | SQW | IC3.7 (SQW/OUT) |
| 4 | VCC | C1.1, IC3.8 (VCC), R1.2, R2.1 |
