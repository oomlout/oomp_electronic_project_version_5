# Qwiic Quad Relay · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Qwiic bus

No-pop row. SDA/MOSI and SCL/SCK share J2, J3 and the J9 programming pads. 3.3V and ground accompany the bus.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C5.1, J2.2, J3.2, J9.2, R17.1, U4.1 (VCC) |
| 4 | GND | ADR0.2, C1.C (-), C3.2, C4.2, C5.2, D6.A, J2.1, J3.1, J4.GND, J4.GNDBREAK, J9.6, LED0.1 and 11 more in the pin evidence |
| 1 | SCL/SCK | J2.4, J3.4, J9.3, U4.9 ((SCL/SCK/A4)4) |
| 2 | SDA/MOSI | J2.3, J3.3, J9.4, U4.7 ((RX/SDA/MOSI/A6)~{6}) |
