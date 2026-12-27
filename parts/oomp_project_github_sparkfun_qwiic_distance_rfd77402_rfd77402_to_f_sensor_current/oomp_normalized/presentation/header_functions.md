# RFD77402 To F Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I2C breakout

Pins 1 to 4 carry GND, +3V3, SDA and SCL. U1 pins 6 and 5 share the bus with both Qwiic connectors.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2 (2_2), C2.2 (2_2), J1.1 (GND_1), J2.1 (GND_1), U1.9 (GND_9), U1.12 (GND_12) |
| 2 | +3V3 | C1.1 (1_1), C2.1 (1_1), J1.2 (VCC_2), J2.2 (VCC_2), JP1.2 (2_2), U1.8 (VDD1_8), U1.10 (VDD2_10) |
| 3 | SDA | J1.3 (SDA_3), J2.3 (SDA_3), R2.2 (2_2), U1.6 (SDA_6) |
| 4 | SCL | J1.4 (SCL_4), J2.4 (SCL_4), R1.2 (2_2), U1.5 (SCL_5) |

## J3 · Sensor interrupt

J3 pin 1 exposes the ~INT net from U1 pin 1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | U1.1 (INT_1) |
