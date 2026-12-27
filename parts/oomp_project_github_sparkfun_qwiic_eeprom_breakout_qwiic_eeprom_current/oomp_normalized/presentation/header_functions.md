# Qwiic EEPROM · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 value CAT24C51 conflicts with RM24C512C symbol. Verify memory device.

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RA / J4 QWIIC_RA

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, I2C0.2, J2.2, J4.2, R2.2, R3.2, R6.2, R7.2, U1.8 (VCC), WP0.2 |
| 4 | GND | C4.2, E0.3, E1.3, E2.3, J2.1, J4.1, POWER0.1, R1.1, U1.4 (GND) |
| 1 | SCL | J2.4, J4.4, R5.1, U1.6 (SCL) |
| 2 | SDA | J2.3, J4.3, R4.1, U1.5 (SDA) |

## J1 · EEPROM write protection

WP exposes the write-protect control.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | WP | R1.2, U1.7 (WP), WP0.1 |
