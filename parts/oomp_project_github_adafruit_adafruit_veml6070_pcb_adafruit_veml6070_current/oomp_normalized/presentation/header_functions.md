# Adafruit VEML6070 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ACK, GND, SCL, SDA, VDD · connects to U1 VEML6070 / R1 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ACK | R4.1, U1.2 (ACK) |
| 2 | GND | C1.2, R3.1, U1.1 (GND) |
| 3 | SCL | R1.1, U1.5 (SCL) |
| 4 | SDA | R2.1, U1.3 (SDA) |
| 1 | VDD | C1.1, R1.2, R2.2, R4.2, U1.6 (VDD) |
