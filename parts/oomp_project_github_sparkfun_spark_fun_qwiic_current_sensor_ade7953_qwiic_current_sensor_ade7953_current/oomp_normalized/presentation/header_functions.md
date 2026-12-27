# Qwiic Current Sensor ADE7953 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, ZX_I, ~{INT} · connects to U1 ADE7953ACPZ / J1 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), JP3.1 (A), JP4.2 (B), R6.2, U1.17 (VDD), U1.7 (PULL_HIGH_1), U1.8 (PULL_HIGH_2) and 2 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1) and 6 more in the pin evidence |
| 4 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), R4.1, U1.27 (PICO/SCL/RX) |
| 3 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), R5.1, U1.26 (POCI/SDA/TX) |
| 5 | ZX_I | U1.21 (ZX_I) |
| 6 | ~{INT} | U1.22 (~{IRQ}) |

## J4 · Differential pair

Exposes A+, A-

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A+ | J5.T, R1.2, R7.1 |
| 2 | A- | J5.R2, J5.S, R1.1, R8.1 |

## J6 · Differential pair

Exposes B+, B-

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B+ | R2.2, R9.1 |
| 2 | B- | R2.1, R10.1 |
