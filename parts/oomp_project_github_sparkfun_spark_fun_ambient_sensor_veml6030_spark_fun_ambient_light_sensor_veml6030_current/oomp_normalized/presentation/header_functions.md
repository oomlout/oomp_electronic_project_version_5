# Spark Fun Ambient Light Sensor VEML6030 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, ~{INT} · connects to U1 VEML6030 / J1 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J1.2, J2.2, JP1.2, JP3.2, R3.2, R5.2, U1.P6 (VCC) |
| 1 | GND | C1.2, D1.C, J1.1, J2.1, JP2.2, U1.P1 (GND) |
| 4 | SCL | J1.4, J2.4, R2.1, U1.P5 (SCL) |
| 3 | SDA | J1.3, J2.3, R1.1, U1.P2 (SDA) |
| 5 | ~{INT} | R5.1, U1.P3 (~{INT}) |
