# Spark Fun Qwiic FS3000 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RA / J3 QWIIC_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | ADC-REF0.1, C1.1, I2C0.2, J2.2, J3.2, JP1.2, U1.2 (VDD) |
| 1 | GND | C1.2, C2.2, C4.2, D2.C, J2.1, J3.1, U1.3 (VSS) |
| 4 | SCL | J2.4, J3.4, R4.1, U1.7 (SCL) |
| 3 | SDA | J2.3, J3.3, R3.1, U1.6 (SDA) |

## J1 · Sensor reference signals

ADC-REF and VCM expose the sensor reference and common-mode pins.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ADC-REF | ADC-REF0.2, C2.1, U1.1 (VREG) |
| 1 | VCM | C4.1, U1.10 (VCM) |
