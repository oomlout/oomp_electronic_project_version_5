# Adafruit INA260 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes ALERT, GND, IN+, IN-, SCL, SDA, VBUS and more · connects to IC1 INA260 / R2 10K

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ALERT | IC1.7 (ALERT) |
| 2 | GND | C1.2, IC1.11 (GND), IC1.13 (GND), IC1.6 (GND), R3.1, R4.1 |
| 7 | IN+ | IC1.1 (IN+), IC1.2 (IN+), IC1.3 (IN+), SJ1.1, X1.P$3 (1) |
| 8 | IN- | IC1.14 (IN-), IC1.15 (IN-), IC1.16 (IN-), X1.P$4 (2) |
| 3 | SCL | IC1.9 (SCL), R2.2 |
| 4 | SDA | IC1.8 (SDA), R1.2 |
| 6 | VBUS | IC1.12 (VBUS), SJ1.2 |
| 1 | VCC | C1.1, IC1.10 (VS), R1.1, R2.1, SJ3.1, SJ4.1 |
