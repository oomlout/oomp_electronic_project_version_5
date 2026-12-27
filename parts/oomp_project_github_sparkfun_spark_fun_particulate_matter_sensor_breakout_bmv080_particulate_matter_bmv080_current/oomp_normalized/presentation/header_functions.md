# Particulate Matter Sensor BMV080 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, AB0, AB1, GND, IRQ, SCL, SDA · connects to U1 BMV080 / J1 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, J1.2 (Pin_2), JP4.2 (C), R1.1, R2.1, R4.1, U1.1 (VDDL), U1.10 (VDDD) and 2 more in the pin evidence |
| 2 | AB0 | JP2.2 (C), U1.11 (POCI/AB0) |
| 7 | AB1 | JP3.2 (C), U1.4 (~{CS}/AB1) |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, J1.1 (Pin_1), JP1.3 (B), JP2.3 (B), JP3.3 (B), U1.2 (VSSA), U1.9 (VSSD) |
| 1 | IRQ | U1.12 (IRQ) |
| 3 | SCL | J1.4 (Pin_4), R3.1, U1.6 (SCK/SCL) |
| 4 | SDA | J1.3 (Pin_3), R5.1, U1.5 (PICO/SDA) |
