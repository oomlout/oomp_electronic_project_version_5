# CAP1203 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Touch bus

SCL and SDA reach U2 and both Qwiic sockets. INT is also exposed.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, J1.2, J2.2, JP1.2, JP2.2, JP3.2, R3.1, U2.4 (VDD) |
| 1 | GND | C1.2, C2.2, D2.C, J1.1, J2.1, U2.5 (GND) |
| 4 | SCL | J1.4, J2.4, R4.1, U2.3 (SMCLK) |
| 3 | SDA | J1.3, J2.3, R5.1, U2.2 (SMDAT) |
| 5 | ~{INT} | D3.C, R2.1, U2.1 (~{ALERT}) |

## J3 · Electrodes

CS1 through CS3 reach U2 without a chip-select bus.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CS1 | S1.1, U2.8 (CS1) |
| 2 | CS2 | S1.2, U2.7 (CS2) |
| 3 | CS3 | S1.3, U2.6 (CS3) |
