# Adafruit PCF8523 RTC HVSON · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, SQW, VCC · connects to IC1 RTC_PCF8523/T / IC2 RTC_PCF8523/TK

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | B1.-, C1.2, C2.2, IC1.4 (VSS), IC2.4 (VSS) |
| 2 | SCL | IC1.6 (SCL), IC2.6 (SCL), R2.2 |
| 3 | SDA | IC1.5 (SDA), IC2.5 (SDA), R1.1 |
| 1 | SQW | IC1.7 (~{INT1/CLK}), IC2.7 (~{INT1/CLK}) |
| 4 | VCC | C2.1, R3.1, SJ1.2, SJ2.2 |
