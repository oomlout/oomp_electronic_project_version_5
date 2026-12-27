# Spark Fun ACS723 Current Sensor Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Current sensor output

Pin 2 carries U1 VIOUT with C2 to ground. Pins 1 and 3 are VCC and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, JP1.1, U1.5 (GND) |
| 2 | Net-(U1-VIOUT) | C2.1, U1.7 (VIOUT) |
| 1 | VCC | C1.1, R1.2, U1.8 (VCC) |

## J3 · Current path

Pin 1 joins J4 and U1 IP− pins 3/4. Pin 2 joins J2 and U1 IP+ pins 1/2.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | IP+ | J2.P$1 (1), U1.1 (IP+), U1.2 (IP+) |
| 1 | IP- | J4.P$1 (1), U1.3 (IP-), U1.4 (IP-) |
