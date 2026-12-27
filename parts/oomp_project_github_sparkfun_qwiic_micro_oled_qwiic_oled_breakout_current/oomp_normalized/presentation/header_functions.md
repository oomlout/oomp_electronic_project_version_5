# Qwiic OLED Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · OLED I²C pads

Unpopulated row shares D0/SCL and D1/SDA with both Qwiic ports. D2 joins D1 at OLED1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D0/SCL/SCK | J1.4, J2.4, OLED1.16 (D0/SCK), R14.1 |
| 3 | D1/SDA/PICO | J1.3, J2.3, OLED1.17 (D1/MOSI), OLED1.18 (D2), R13.1 |
| 1 | GND | ADR0.1, C1.2, C4.2, C5.2, C6.2, C7.2, J1.1, J2.1, OLED1.1 (GND), OLED1.10 (BS2), OLED1.27 (VLSS), OLED1.28 (GND) and 2 more in the pin evidence |
| 2 | VDD | C4.1, C6.1, I2C0.2, J1.2, J2.2, OLED1.6 (VBAT), OLED1.8 (VDD), OLED1.9 (BS1), R2.1, R3.2 |
