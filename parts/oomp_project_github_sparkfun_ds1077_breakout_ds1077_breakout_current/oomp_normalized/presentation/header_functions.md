# DS1077 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CTRL0, CTRL1, GND, OUT1, OUT2, SCL, SDA and more · connects to U$1 DS1077

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CTRL0 | U$1.5 (CTRL0) |
| 8 | CTRL1 | U$1.6 (CTRL1) |
| 6 | GND | C1.2, U$1.4 (GND) |
| 3 | OUT1 | U$1.1 (OUT1) |
| 4 | OUT2 | U$1.2 (OUT0) |
| 2 | SCL | U$1.8 (SCL) |
| 1 | SDA | U$1.7 (SDA) |
| 5 | VCC | C1.1, U$1.3 (VCC) |
