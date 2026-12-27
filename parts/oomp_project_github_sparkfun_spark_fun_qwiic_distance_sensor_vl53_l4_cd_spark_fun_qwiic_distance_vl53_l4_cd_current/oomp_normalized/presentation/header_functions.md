# Spark Fun Qwiic Distance VL53 L4 CD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, ~{INT}, ~{SHUT} · connects to U1 VL53L4CD / J2 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, I2C0.2, J2.2, J4.2, JP9.2, R2.2, R3.2, U1.1 (VCC), U1.11 (VCC) |
| 1 | GND | C1.2, C4.2, J2.1, J4.1, PWR0.1, U1.12 (GND), U1.2 (GND), U1.3 (GND), U1.4 (GND), U1.6 (GND) |
| 4 | SCL | J2.4, J4.4, R5.1, U1.10 (SCL) |
| 3 | SDA | J2.3, J4.3, R4.1, U1.9 (SDA) |
| 5 | ~{INT} | R1.1, U1.7 (~{INT}) |
| 6 | ~{SHUT} | R2.1, U1.5 (~{SHUT}) |
