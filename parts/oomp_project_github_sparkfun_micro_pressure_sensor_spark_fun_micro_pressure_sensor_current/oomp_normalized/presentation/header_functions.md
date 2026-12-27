# Spark Fun Micro Pressure Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 Qwiic / J2 Qwiic

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J1.2, J2.2, PWR0.1, R4.1, U1.12 (VDD) |
| 1 | GND | C1.2, D1.C, J1.1, J2.1, U1.10 (GND) |
| 4 | SCL | J1.4, J2.4, R2.1, U1.3 (SCLK/SCL) |
| 3 | SDA | J1.3, J2.3, R1.1, U1.2 (MOSI/SDA) |

## J4 · Control and status

Use the control or status pins · Exposes EOC, ~{RESET} · connects to U1 MPR Series / R4 2.2k

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EOC | U1.8 (EOC) |
| 1 | ~{RESET} | R4.2, U1.9 (~{RESET}) |
