# MAX30105 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 5V, GND, SCL, SDA, ~{INT} · connects to Q2 200mA/50V / R2 4.7K

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C1.1, C5.1, JP2.2, JP3.2, U1.1 (IN), U1.3 (EN), U2.10 (VLED+), U2.9 (VLED+) |
| 4 | GND | C1.2, C3.2, C4.2, C5.2, U1.2 (GND), U1.4 (BP), U2.12 (GND), U2.4 (PGND) |
| 1 | SCL | Q2.3 (D), R2.1 |
| 2 | SDA | Q1.3 (D), R1.1 |
| 5 | ~{INT} | R5.1, U2.13 (~{INT}) |
