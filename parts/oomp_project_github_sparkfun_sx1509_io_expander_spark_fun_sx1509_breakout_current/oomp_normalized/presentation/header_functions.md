# Spark Fun SX1509 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I/O controller

SCL and SDA reach U1 alongside INT and RESET.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, JP2.4, R1.2, R3.2, R5.2, R6.2, SJ1.2, SJ2.2, SJ3.2, U1.12 (VDDM) |
| 3 | GND | C1.2, C2.2, C3.2, JP2.3, JP3.2, JP4.20, SJ4.3, SJ5.3, SJ7.1, SJ9.1, U1.17 (GND), U1.29 (GND) and 1 more in the pin evidence |
| 6 | SCL | JP2.6, R2.1, U1.25 (SCL) |
| 5 | SDA | JP2.5, R4.1, U1.24 (SDA) |
| 1 | ~{INT} | R1.1, U1.9 (~{INT}) |
| 2 | ~{RESET} | JP2.2, R3.1, U1.23 (~{RESET}) |

## JP2 · Clock access

SCL and SDA reach U1 alongside OSCIO and RESET.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, JP1.4, R1.2, R3.2, R5.2, R6.2, SJ1.2, SJ2.2, SJ3.2, U1.12 (VDDM) |
| 3 | GND | C1.2, C2.2, C3.2, JP1.3, JP3.2, JP4.20, SJ4.3, SJ5.3, SJ7.1, SJ9.1, U1.17 (GND), U1.29 (GND) and 1 more in the pin evidence |
| 1 | OSCIO | U1.11 (OSCIO) |
| 6 | SCL | JP1.6, R2.1, U1.25 (SCL) |
| 5 | SDA | JP1.5, R4.1, U1.24 (SDA) |
| 2 | ~{RESET} | JP1.2, R3.1, U1.23 (~{RESET}) |

## JP3 · Bank 1

Ports 0 to 7 reach U1. Check supply and ground jumper selections.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 0 | U1.27 (I/O[0]) |
| 6 | 1 | U1.28 (I/O[1]) |
| 8 | 2 | U1.1 (I/O[2]) |
| 10 | 3 | U1.2 (I/O[3]) |
| 14 | 4 | U1.5 (I/O[4]) |
| 16 | 5 | U1.6 (I/O[5]) |
| 18 | 6 | U1.7 (I/O[6]) |
| 20 | 7 | U1.8 (I/O[7]) |
| 2 | GND | C1.2, C2.2, C3.2, JP1.3, JP2.3, JP4.20, SJ4.3, SJ5.3, SJ7.1, SJ9.1, U1.17 (GND), U1.29 (GND) and 1 more in the pin evidence |
| 1 | PWRBUSA | SJ6.1, SJ7.2 |
| 11 | PWRBUSA | SJ6.1, SJ7.2 |
| 13 | PWRBUSA | SJ6.1, SJ7.2 |
| 15 | PWRBUSA | SJ6.1, SJ7.2 |
| 17 | PWRBUSA | SJ6.1, SJ7.2 |
| 19 | PWRBUSA | SJ6.1, SJ7.2 |
| 3 | PWRBUSA | SJ6.1, SJ7.2 |
| 5 | PWRBUSA | SJ6.1, SJ7.2 |
| 7 | PWRBUSA | SJ6.1, SJ7.2 |
| 9 | PWRBUSA | SJ6.1, SJ7.2 |
| 12 | VCC1 | C2.1, SJ2.1, SJ6.2, U1.4 (VCC1) |

## JP4 · Bank 2

Ports 8 to 15 reach U1. Check supply and ground jumper selections.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 8 | U1.13 (I/O[8]) |
| 4 | 9 | U1.14 (I/O[9]) |
| 6 | 10 | U1.15 (I/O[10]) |
| 8 | 11 | U1.16 (I/O[11]) |
| 12 | 12 | U1.19 (I/O[12]) |
| 14 | 13 | U1.20 (I/O[13]) |
| 16 | 14 | U1.21 (I/O[14]) |
| 18 | 15 | U1.22 (I/O[15]) |
| 20 | GND | C1.2, C2.2, C3.2, JP1.3, JP2.3, JP3.2, SJ4.3, SJ5.3, SJ7.1, SJ9.1, U1.17 (GND), U1.29 (GND) and 1 more in the pin evidence |
| 1 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 11 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 13 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 15 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 17 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 19 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 3 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 5 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 7 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 9 | Net-(JP4-Pad1) | SJ8.1, SJ9.2 |
| 10 | VCC2 | C3.1, SJ3.1, SJ8.2, U1.18 (VCC2) |
