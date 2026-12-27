# Adafruit DS3231 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 32KHZ, GND, SCL, SDA, SQW, VBAT, VCC and more · connects to IC2 DS3231/SO / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 32KHZ | IC2.1 (32KHZ) |
| 2 | GND | B1.-, C3.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC2.13 (GND), IC2.5 (NC) and 7 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC2.16 (SCL), R1.1 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC2.15 (SDA), R2.1 |
| 7 | SQW | IC2.3 (SQW/INT) |
| 5 | VBAT | B1.+$1 (+), B1.+$2 (+), IC2.14 (VBAT) |
| 1 | VCC | C3.1, C5.1, CONN3.2 (V+), CONN4.2 (V+), IC2.2 (VCC), R1.2, R2.2, SJ1.1 |
| 8 | !RTC_RST | IC2.4 (/RST) |
