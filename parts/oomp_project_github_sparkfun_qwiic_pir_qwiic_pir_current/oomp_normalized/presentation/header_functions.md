# Qwiic PIR · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC / J3 QWIIC

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, D2.2 (C), I2C0.2, INT0.2, J2.2, J3.2, J7.2, PWR0.2, R3.2, U1.VDD (VCC), U4.1 (VCC) |
| 4 | GND | ADR0.1, C2.2, D1.C, D2.1 (A), J2.1, J3.1, J7.6, R5.1, U1.GND, U4.14 (GND) |
| 1 | SCL | J2.4, J3.4, J7.3, R2.1, U4.9 ((SCL/SCK/A4)4) |
| 2 | SDA | J2.3, J3.3, J7.4, R1.1, U4.7 ((RX/SDA/SDI/A6)~{6}) |

## J5 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U4 ATTINY84-ARDUINO

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R11.1, U4.13 ((A0)0) |
