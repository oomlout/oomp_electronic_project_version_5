# SparkFun Qwiic ADXL313 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RA / J4 QWIIC_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | I2C0.2, J2.2, J4.2, JP1.2, R1.2, R2.2, R6.1 |
| 1 | GND | ADR0.1, C2.C (-), C4.2, D2.C, J2.1, J4.1, U1.1 (GND), U1.3 (GND), U1.4 (GND), U1.EPAD (GND) |
| 4 | SCL | J2.4, J4.4, R4.1, U1.26 (SCL/SCLK) |
| 3 | SDA | J2.3, J4.3, R3.1, U1.24 (SDA/SDI/SDIO) |

## J7 · Chip select and address

The CS and shared SDO/address lines supplement the clock and data pins on a separate header.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SDO/ADR | ADR0.2, R2.1, U1.23 (SDO/ADR) |
| 1 | ~{CS} | R1.1, U1.6 (~{CS}) |

## J1 · Control and status

Use the control or status pins · Exposes INT1, INT2 · connects to U1 ADXL313

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | U1.20 (INT1) |
| 2 | INT2 | U1.21 (INT2) |
