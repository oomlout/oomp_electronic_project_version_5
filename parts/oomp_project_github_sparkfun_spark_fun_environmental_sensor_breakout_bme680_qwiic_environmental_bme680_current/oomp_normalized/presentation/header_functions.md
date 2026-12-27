# SparkFun BME680 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Shared clock and data

Shared clock and data pins expose I²C and part of the SPI interface. Chip select and SDO are separate.

[Highlight B1](functional_blocks.html#a1aca7/B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, I2CPU0.2, J2.5, J5.2, J7.2, PWRLED0.2, R1.2, R5.2, U1.6 (VDDIO), U1.8 (VDD) |
| 1 | GND | ADDR0.1, C1.2, C2.2, D1.C, J2.6, J5.1, J7.1, U1.1 (GND), U1.7 (GND) |
| 4 | SCK/SCL | J2.4, J5.4, J7.4, R4.1, U1.4 (SCK/SCL) |
| 3 | SDI/SDA | J2.2, J5.3, J7.3, R3.1, U1.3 (SDI/SDA) |

## J2 · I²C access + SPI access

Exposes 3.3V, GND, SCK/SCL, SDI/SDA, SDO/ADR, ~{CS} · connects to U1 BME680 Air Quality Sensor / J1 I2C

[Highlight B6](functional_blocks.html#a1aca7/B6) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C2.1, I2CPU0.2, J1.2, J5.2, J7.2, PWRLED0.2, R1.2, R5.2, U1.6 (VDDIO), U1.8 (VDD) |
| 6 | GND | ADDR0.1, C1.2, C2.2, D1.C, J1.1, J5.1, J7.1, U1.1 (GND), U1.7 (GND) |
| 4 | SCK/SCL | J1.4, J5.4, J7.4, R4.1, U1.4 (SCK/SCL) |
| 2 | SDI/SDA | J1.3, J5.3, J7.3, R3.1, U1.3 (SDI/SDA) |
| 3 | SDO/ADR | ADDR0.2, R1.1, U1.5 (SDO/ADR) |
| 1 | ~{CS} | R5.1, U1.2 (~{CS}) |
