# Adafruit ADT7410 I2 C Temperature Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes A0, A1, CT, GND, INT, SCL, SDA and more · connects to U1 ADT7410 / R2 10K

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R5.2, U1.3 (A0) |
| 6 | A1 | R6.2, U1.4 (A1) |
| 8 | CT | R3.1, U1.6 (CT) |
| 2 | GND | C1.2, C2.2, R5.1, R6.1, U1.7 (GND) |
| 7 | INT | R4.1, U1.5 (INT) |
| 3 | SCL | R2.1, U1.1 (SCL) |
| 4 | SDA | R1.1, U1.2 (SDA) |
| 1 | VDD | C1.1, C2.1, R1.2, R2.2, R3.2, R4.2, U1.8 (VDD) |
