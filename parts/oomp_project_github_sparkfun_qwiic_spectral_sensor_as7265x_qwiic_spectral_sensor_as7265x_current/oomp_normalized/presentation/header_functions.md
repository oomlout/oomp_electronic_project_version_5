# Qwiic Spectral Sensor AS7265x · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · Sensor serial access

RX/SCL and TX/SDA reach U1 and J1/J4 with 3.3V and ground. For UART the source specifies closing JP2 and clearing JP1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | BULB1.A, C1.1, C2.1, C3.1, D1.A, J1.2, J2.4, J4.2, J5.2, JP1.2, JP4.2, JP7.2 and 21 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, D4.C, J1.1, J2.6, J4.1, J5.6, JP2.1, U1.16 (GND), U2.4 (GND), C4.2 and 9 more in the pin evidence |
| 4 | RX/SCL | J1.4, J2.3, J4.4, R11.1, U1.11 (RX/SCL) |
| 3 | TX/SDA | J1.3, J2.2, J4.3, R12.1, U1.12 (TX/SDA) |

## J2 · Sensor serial access

RX/SCL and TX/SDA reach U1 and J1/J4 with 3.3V and ground. For UART the source specifies closing JP2 and clearing JP1. Two spare pads.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | BULB1.A, C1.1, C2.1, C3.1, D1.A, J1.2, J4.2, J5.2, J8.2, JP1.2, JP4.2, JP7.2 and 21 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, D4.C, J1.1, J4.1, J5.6, J8.1, JP2.1, U1.16 (GND), U2.4 (GND), C4.2 and 9 more in the pin evidence |
| 3 | RX/SCL | J1.4, J4.4, J8.4, R11.1, U1.11 (RX/SCL) |
| 2 | TX/SDA | J1.3, J4.3, J8.3, R12.1, U1.12 (TX/SDA) |
| 1 | unconnected-(J2-Pad1) | — |
| 5 | unconnected-(J2-Pad5) | — |

## J3 · Interrupt and reset

INT reaches U1. RST reaches U1 and U4 with pull-up R4.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | U1.9 (~{INT}) |
| 2 | ~{RST} | R4.1, U1.2 (~{RST}), U4.2 (~{RST}) |
