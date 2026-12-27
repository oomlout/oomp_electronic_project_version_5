# Adafruit INA219 Cur Power Monitor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC, VIN+, VIN- · connects to U1 INA219BIDCNT / R5 0.1/1% (PT2512FK-070R1L)

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2 (P$2), R1.1, R2.1, U1.3 (GND) |
| 3 | SCL | R3.1, U1.5 (SCL) |
| 4 | SDA | R4.1, U1.6 (SDA) |
| 1 | VCC | C1.1 (P$1), R3.2, R4.2, SJ1.1, SJ2.1, U1.4 (VCC) |
| 6 | VIN+ | J1.2, R5.2, U1.1 (VIN+) |
| 5 | VIN- | J1.1, R5.1, U1.2 (VIN-) |

## J1 · Current sense pair

VIN+ and VIN- expose the two current monitor sense connections.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | VIN+ | JP1.6, R5.2, U1.1 (VIN+) |
| 1 | VIN- | JP1.5, R5.1, U1.2 (VIN-) |
