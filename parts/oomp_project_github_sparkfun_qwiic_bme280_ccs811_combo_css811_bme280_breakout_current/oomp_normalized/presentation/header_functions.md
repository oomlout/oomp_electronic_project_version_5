# SparkFun Qwiic CCS811 and BME280 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 Qwiic Right Angle / J3 Qwiic Right Angle

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, J1.2, J3.2, JP1.2, R2.2, R3.2, R6.2, U2.6 (VDD), U3.2 (~{CS}), U3.6 (VDDIO), U3.8 (VDD) |
| 1 | GND | ADR1.1, ADR2.1, C1.2, C2.2, J1.1, J3.1, R4.1, U2.EP (GND), U3.1 (GND), U3.7 (GND) |
| 4 | SCL | J1.4, J3.4, R14.1, U2.10 (SCL), U3.4 (SCK/SCL) |
| 3 | SDA | J1.3, J3.3, R13.1, U2.9 (SDA), U3.3 (SDI/SDA) |

## J2 · Control and status

Use the control or status pins · Exposes ~{INT}, ~{RST}, ~{WAKE} · connects to U2 CCS811 / R2 4.7k

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ~{INT} | U2.3 (~{INT}) |
| 3 | ~{RST} | R2.1, U2.2 (~{RESET}) |
| 1 | ~{WAKE} | R4.2, U2.7 (~{WAKE}) |
