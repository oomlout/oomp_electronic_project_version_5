# Qwiic Haptic Driver DA7280 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Haptic bus

SCL and SDA reach U1. J3 takes VDD while the Qwiic sockets use QWIIC_BUS. Check JP4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, D1.C, J1.1, J2.1, U1.P6 (GND1), U1.P7 (GND2) |
| 4 | SCL | J1.4, J2.4, R2.1, U1.P11 (SCL) |
| 3 | SDA | J1.3, J2.3, R1.1, U1.P10 (SDA) |
| 2 | VDD | C1.1, C2.1, JP1.2, JP2.2, JP4.2, R3.2, U1.P4 (VDD) |

## J5 · Logic rail

VDDIO reaches U1 and JP2. Verify JP2 state before feeding the logic supply.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDDIO | JP2.1, U1.P9 (VDDIO) |

## J4 · Drive control

GPI0/PWM, GPI1, GPI2 and INT go directly to U1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPI0/PWM | U1.P3 (PWM/GPI0) |
| 2 | GPI1 | U1.P2 (GPI1) |
| 3 | GPI2 | U1.P1 (GPI2) |
| 4 | ~{INT} | R3.1, U1.P12 (~{IRQ}) |
