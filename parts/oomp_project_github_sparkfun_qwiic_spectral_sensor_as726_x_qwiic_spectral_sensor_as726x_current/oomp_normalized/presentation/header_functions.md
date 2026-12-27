# Qwiic Spectral Sensor AS726x · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · I²C access + UART serial

Exposes 3.3V, GND, RX/SCL, TX/SDA · connects to J1 Qwiic Right Angle / J4 Qwiic Right Angle

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, D1.A, D4.A, J1.2, J2.VCC (4), J4.2, J5.2, JP1.2, JP4.2, R3.2 and 6 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, J1.1, J2.GND (6), J4.1, J5.6, JP2.1, U1.16 (GND), U3.4 (GND) |
| 4 | RX/SCL | J1.4, J2.TXO (3), J4.4, R14.1, U1.11 (RX/SCL) |
| 3 | TX/SDA | J1.3, J2.RXI (2), J4.3, R13.1, U1.12 (TX/SDA) |

## J3 · Control and status

Use the control or status pins · Exposes ~{INT}, ~{RST} · connects to U1 IR

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | U1.13 (~{INT}) |
| 2 | ~{RST} | R4.1, U1.2 (~{RST}) |
