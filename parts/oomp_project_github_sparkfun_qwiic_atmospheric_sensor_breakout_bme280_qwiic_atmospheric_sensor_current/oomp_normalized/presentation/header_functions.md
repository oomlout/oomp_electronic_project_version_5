# SparkFun Qwiic BME280 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Shared clock and data

Shared clock and data pins expose I²C and part of the SPI interface. Chip select and SDO are separate.

[Highlight B1](functional_blocks.html#655b72/B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, J1.2, J2.2, JP1.2, JP2.2, JP4.2, R2.2, U1.6 (VDDIO), U1.8 (VDD) |
| 1 | GND | C1.2, C2.2, D1.C, J1.1, J2.1, JP3.1, U1.1 (GND), U1.7 (GND) |
| 4 | SCK/SCL | J1.4, J2.4, R4.1, U1.4 (SCK/SCL) |
| 3 | SDI/SDA | J1.3, J2.3, R3.1, U1.3 (SDI/SDA) |

## J4 · Chip select and address

The CS and shared SDO/address lines supplement the clock and data pins on a separate header.

[Highlight B6](functional_blocks.html#655b72/B6) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SDO/ADR | JP3.2, U1.5 (SDO/ADR) |
| 1 | ~{CS} | R1.1, U1.2 (~{CS}) |
