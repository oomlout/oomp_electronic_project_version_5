# Adafruit DRV2605 L · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, IN/TRIG, SCL, SDA, VIN · connects to U1 DRV2605LDGS / R2 10K

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.1, C2.2, U1.8 (GND) |
| 5 | IN/TRIG | U1.4 (IN/TRIG) |
| 3 | SCL | R2.1, U1.2 (SCL) |
| 4 | SDA | R1.1, U1.3 (SDA) |
| 1 | VIN | C2.1, R1.2, R2.2, U1.10 (VDD), U1.5 (EN), U1.6 (VDD) |
