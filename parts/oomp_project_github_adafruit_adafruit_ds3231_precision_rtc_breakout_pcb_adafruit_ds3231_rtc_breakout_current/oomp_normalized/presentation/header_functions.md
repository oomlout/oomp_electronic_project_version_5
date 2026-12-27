# Adafruit DS3231 RTC Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, 32KHZ, GND, SCL, SDA, SQW, VBAT and more · connects to IC1 DS3231/SO / R2 10K

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, IC1.2 (VCC), R1.1, R2.1 |
| 6 | 32KHZ | IC1.1 (32KHZ) |
| 2 | GND | B1.-, C1.1, IC1.13 (GND) |
| 3 | SCL | IC1.16 (SCL), R2.2 |
| 4 | SDA | IC1.15 (SDA), R1.2 |
| 7 | SQW | IC1.3 (SQW/INT) |
| 5 | VBAT | B1.+$1 (+), IC1.14 (VBAT) |
| 8 | ~{RTC_RST} | IC1.4 (/RST) |
