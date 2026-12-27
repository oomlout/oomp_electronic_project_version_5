# Adafruit INA169 Cur Power Monitor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Current sense and output

VIN+ and VIN- expose both sense pins. OUT carries the current monitor signal.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, R1.2, U1.2 (GND) |
| 5 | OUT | R1.1, U1.1 (OUT) |
| 1 | VCC | C1.1, U1.5 (VCC) |
| 4 | VIN+ | J1.2, RSHUNT0.2, U1.3 (VIN+) |
| 3 | VIN- | J1.1, RSHUNT0.1, U1.4 (VIN-) |
