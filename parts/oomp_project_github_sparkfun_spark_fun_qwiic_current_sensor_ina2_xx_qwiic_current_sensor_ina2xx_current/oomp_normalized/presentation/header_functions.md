# Qwiic Current Sensor INA2XX · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** JP3 selects R2 15mR shunt from IN+ to IN-. R8 10k spans IN+ and IN-. J3 01x06 has five pins.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, ~{ALERT} · connects to U2 INA228 / J1 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), R1.2, R6.2, R7.2, U2.6 (VS) |
| 1 | GND | C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), JP5.1 (A), JP6.1 (A), U2.7 (GND) |
| 4 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), R4.1, U2.5 (SCL) |
| 3 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), R5.1, U2.4 (SDA) |
| 5 | ~{ALERT} | R6.1, U2.3 (~{ALERT}) |
