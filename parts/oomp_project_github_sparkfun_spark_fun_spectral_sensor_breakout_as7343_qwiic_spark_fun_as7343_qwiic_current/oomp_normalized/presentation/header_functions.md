# SparkFun Spectral Sensor - AS7343 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, GPIO, SCL, SDA, ~{INT} · connects to U2 AS7343 / J1 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C5.1, D2.2 (A), D3.2 (A), J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), U1.1 (VIN), U1.3 (EN) |
| 1 | GND | C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), U1.2 (GND), U2.3 (GND), U2.5 (PGND) |
| 5 | GPIO | U2.6 (GPIO) |
| 4 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), Q1.3 (D), R5.2 |
| 3 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), Q2.3 (D), R4.1 |
| 6 | ~{INT} | R2.1, U2.7 (~{INT}) |
