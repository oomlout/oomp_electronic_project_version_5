# Qwiic RTC RV8803 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CLKOE, CLKOUT, GND, SCL, SDA, ~{EVI} and more · connects to U1 RV-8803 / J1 QWIIC

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | D1.1 (A), I2C0.2, J1.2, J2.2, LED0.2, R1.2, R2.2 |
| 8 | CLKOE | R6.2, U1.4 (CLKOE) |
| 7 | CLKOUT | U1.2 (CLKOUT) |
| 1 | GND | BT2.GND (-), C1.1, D2.C, J1.1, J2.1, R6.1, S1.3 (2), U1.5 (GND) |
| 4 | SCL | J1.4, J2.4, R4.2, U1.8 (SCL) |
| 3 | SDA | J1.3, J2.3, R5.2, U1.1 (SDA) |
| 5 | ~{EVI} | R1.1, S1.1, U1.7 (EVI) |
| 6 | ~{INT} | R2.1, U1.6 (~{INT}) |
