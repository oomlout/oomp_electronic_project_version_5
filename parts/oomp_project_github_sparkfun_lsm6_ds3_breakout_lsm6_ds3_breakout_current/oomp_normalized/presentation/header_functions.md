# LSM6 DS3 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Power rails

Exposes 3.3V

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C4.1, JP1.5, L1.1, R3.2, SJ1.3, SJ2.2, U2.5 (VDDIO) |

## JP11 · Ground access

Connect the common return · Exposes GND

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C4.2, JP1.6, SJ1.1, SJ3.1, SJ4.1, U2.6 (GND), U2.7 (GND) |

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CS, GND, SCL, SDA, SDO/SA0 · connects to U2 LSM6DS3 / R1 4.7K

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C4.1, JP2.1, L1.1, R3.2, SJ1.3, SJ2.2, U2.5 (VDDIO) |
| 1 | CS | R3.1, U2.12 (CS) |
| 6 | GND | C3.2, C4.2, JP11.1, SJ1.1, SJ3.1, SJ4.1, U2.6 (GND), U2.7 (GND) |
| 3 | SCL | R1.1, U2.13 (SCL) |
| 4 | SDA | R2.1, U2.14 (SDA) |
| 2 | SDO/SA0 | SJ1.2, U2.1 (SDO/SA0) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes INT1, INT2, OCS, SCX, SDX · connects to U2 LSM6DS3

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT1 | U2.4 (INT1) |
| 1 | INT2 | U2.9 (INT2) |
| 3 | OCS | U2.10 (OCS) |
| 4 | SCX | SJ4.2, U2.3 (SCX) |
| 5 | SDX | SJ3.2, U2.2 (SDX) |
