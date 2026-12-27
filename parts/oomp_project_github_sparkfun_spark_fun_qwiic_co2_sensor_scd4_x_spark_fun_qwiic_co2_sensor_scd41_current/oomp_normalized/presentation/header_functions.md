# Spark Fun Qwiic CO2 Sensor SCD41 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** SCD40 and SCD41 assembly variant unresolved

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_RA / J2 QWIIC_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, I2C0.2, J1.2, J2.2, PWR0.2, U1.19 (VDDH), U1.7 (VDD) |
| 1 | GND | C1.2, C2.2, D1.C, J1.1, J2.1, U1.20 (GND), U1.6 (GND), U1.CP (GND) |
| 4 | SCL | J1.4, J2.4, R1.1, U1.9 (SCL) |
| 3 | SDA | J1.3, J2.3, R2.1, U1.10 (SDA) |
