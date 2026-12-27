# Spark Fun Qwiic 12 Bit ADC 4 Channel ADS1015 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes A0, A1, A2, A3, ALRT, GND, SCL and more · connects to J1 QWIIC_CONNECTORJS-1MM / J2 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | A0 | J4.4, U1.4 (AIN0) |
| 5 | A1 | J4.3, U1.5 (AIN1) |
| 3 | A2 | J4.2, U1.6 (AIN2) |
| 1 | A3 | J4.1, JP4.2, U1.7 (AIN3) |
| 2 | ALRT | U1.2 (ALERT/RDY) |
| 10 | GND | C1.2, J1.1, J2.1, J4.6, JP2.3, R4.1, U1.3 (VSS), VR1.3 (CW) |
| 9 | GND | C1.2, J1.1, J2.1, J4.6, JP2.3, R4.1, U1.3 (VSS), VR1.3 (CW) |
| 4 | SCL | J1.4, J2.4, JP3.3, R2.1, U1.10 (SCL) |
| 6 | SDA | J1.3, J2.3, JP2.1, R1.1, U1.9 (SDA) |
| 8 | VCC | C1.1, D1.A, J1.2, J2.2, J4.5, JP1.2, R3.2, U1.8 (VDD), VR1.1 (CCW) |
