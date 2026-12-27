# Qwiic Directional Pad · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access

SCL/SDA reach U4 and the Qwiic pair.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, D2.1 (A), J1.2 (Pin_2), J3.2 (Pin_2), JP1.2 (B), JP2.2 (B), JP3.2 (B), JP4.2 (B), JP6.2 (C), R4.2, R8.2, R9.2 and 4 more in the pin evidence |
| 1 | GND | C1.2, D1.1 (K), J1.1 (Pin_1), J3.1 (Pin_1), R1.1, R2.1, R3.1, SW2.10 (GND), SW2.3 (GND), SW2.6 (GND), SW2.8 (GND), SW2.9 (GND) and 1 more in the pin evidence |
| 4 | SCL | J1.4 (Pin_4), J3.4 (Pin_4), R7.2, U4.14 (SCL) |
| 3 | SDA | J1.3 (Pin_3), J3.3 (Pin_3), R13.2, U4.15 (SDA) |

## J2 · RGB and interrupt

IO5–7 share the LED links. INT reaches R4 and U4.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IO5/Blue | JP5.2 (B), U4.10 (IO5) |
| 2 | IO6/Green | JP7.2 (B), U4.11 (IO6) |
| 3 | IO7/Red | JP8.2 (B), U4.12 (IO7) |
| 4 | ~{INT} | R4.1, U4.13 (~{INT}) |
