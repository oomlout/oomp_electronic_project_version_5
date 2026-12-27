# Spark Fun Pressure Sensor BMP581 Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access + SPI access

Exposes GND, INT, SCK/SCL, SDI/SDA, SDO/ADR, VDD, ~{CSB} · connects to U1 BMP581 / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, J1.1, J2.1, R4.1, R5.1, U1.3 (GND), U1.8 (GND), U1.9 (GND) |
| 7 | INT | U1.7 (INT) |
| 4 | SCK/SCL | J1.4, J2.4, R2.2, U1.2 (SCK/SCL) |
| 3 | SDI/SDA | J1.3, J2.3, R1.1, U1.4 (SDI/SDA) |
| 5 | SDO/ADR | JP1.2, U1.5 (SDO/ADR) |
| 2 | VDD | C1.1, J1.2, J2.2, JP2.2, JP3.2, R3.2, R6.2, U1.1 (VDDIO), U1.10 (VDD) |
| 6 | ~{CSB} | JP4.1, U1.6 (CSB) |
