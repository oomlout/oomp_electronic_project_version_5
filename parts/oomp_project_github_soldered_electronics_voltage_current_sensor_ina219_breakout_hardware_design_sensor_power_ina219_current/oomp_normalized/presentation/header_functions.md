# INA219 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K3 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to K2 easyC-SMD / K4 easyC-SMD

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/easyc`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, K2.4 (GND), K2.5 (SHIELD), K4.4 (GND), K4.5 (SHIELD), R3.1, R4.1, U1.3 (GND) |
| 4 | SCL | K2.1 (SCL), K4.1 (SCL), R2.1, U1.5 (SCL) |
| 3 | SDA | K2.2 (SDA), K4.2 (SDA), R1.2, U1.6 (SDA) |
| 2 | VCC | C1.1, JP1.2, JP2.2, JP3.2, K2.3 (3V3), K4.3 (3V3), U1.4 (VS) |
