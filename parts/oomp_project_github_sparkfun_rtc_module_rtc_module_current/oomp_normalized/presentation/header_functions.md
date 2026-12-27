# RTC Module · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, SCL, SDA, SQW · connects to U1 DS1307 / R1 4.7k

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.1, SJ2.2, U1.8 (VCC) |
| 2 | GND | BAT1.GND (-), C1.2, U1.4 (GND) |
| 4 | SCL | R1.1, U1.6 (SCL) |
| 5 | SDA | R2.1, U1.5 (SDA) |
| 3 | SQW | U1.7 (SQW) |
