# Spark Fun Temperature Sensor STTS22 H · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, ~{INT} · connects to U2 STTS22H / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | ADDR1.3, C1.1, I2C_PU0.2, J1.2, J2.2, R3.2, R4.2, R7.1, R8.2, U2.P3 (VDD) |
| 1 | GND | ADDR1.1, C1.2, J1.1, J2.1, LED0.1, U2.P5 (GND), U2.P7 (GND) |
| 4 | SCL | J1.4, J2.4, R1.1, U2.P1 (SCL) |
| 3 | SDA | J1.3, J2.3, R2.1, U2.P6 (SDA) |
| 5 | ~{INT} | R3.1, U2.P2 (~{INT}) |
