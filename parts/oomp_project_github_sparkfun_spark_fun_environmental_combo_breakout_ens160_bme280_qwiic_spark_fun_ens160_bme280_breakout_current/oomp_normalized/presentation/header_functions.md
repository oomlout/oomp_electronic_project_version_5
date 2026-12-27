# Spark Fun ENS160 BME280 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 Qwiic Right Angle / J3 Qwiic Right Angle

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, C6.1, I2C0.2, J1.2, J3.2, LED0.1, R1.2, R3.2, R6.2, R8.2 and 5 more in the pin evidence |
| 1 | GND | BME_ADR0.1, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, J1.1, J3.1, R2.1, R7.1, U1.2 (GND) and 4 more in the pin evidence |
| 4 | SCL | J1.4, J3.4, R14.1, U2.P2 (SCLK/SCL), U3.4 (SCK/SCL) |
| 3 | SDA | J1.3, J3.3, R13.1, U2.P1 (PICO/SDA), U3.3 (SDI/SDA) |

## INT0 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U2 ENS160

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | U2.P6 (~{INT}) |
