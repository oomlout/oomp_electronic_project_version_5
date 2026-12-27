# Pi GRRL Button PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## POWER0 · Power rails

Exposes +5V, GND

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | HEADER0.2 |
| 2 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), HEADER0.14, HEADER0.20, HEADER0.25, HEADER0.30, HEADER0.34, HEADER0.39, HEADER0.6 and 8 more in the pin evidence |

## BUMPERS0 · Bumper switch contacts

Two signal pins run to HEADER0 alongside ground contacts for external buttons.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | A0.3 (P), B0.3 (P), DOWN0.3 (P), HEADER0.14, HEADER0.20, HEADER0.25, HEADER0.30, HEADER0.34, HEADER0.39, HEADER0.6, HEADER0.9, LEFT0.3 (P) and 7 more in the pin evidence |
| 4 | GND | A0.3 (P), B0.3 (P), DOWN0.3 (P), HEADER0.14, HEADER0.20, HEADER0.25, HEADER0.30, HEADER0.34, HEADER0.39, HEADER0.6, HEADER0.9, LEFT0.3 (P) and 7 more in the pin evidence |
| 1 | Net-(BUMPERS0-Pad1) | HEADER0.32 |
| 2 | Net-(BUMPERS0-Pad2) | HEADER0.33 |

## HEADER0 · Gamepad controls

This row exposes the direction, action, start, select and bumper contacts alongside +5V and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | POWER0.1 |
| 14 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 20 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 25 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 30 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 34 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 39 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 6 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 9 | GND | A0.3 (P), B0.3 (P), BUMPERS0.3, BUMPERS0.4, DOWN0.3 (P), LEFT0.3 (P), POWER0.2, RIGHT0.3 (P), SELECT0.3 (P), START0.3 (P), UP0.3 (P), X0.3 (P) and 1 more in the pin evidence |
| 8 | Net-(A0-S) | A0.1 (S) |
| 10 | Net-(B0-S) | B0.1 (S) |
| 32 | Net-(BUMPERS0-Pad1) | BUMPERS0.1 |
| 33 | Net-(BUMPERS0-Pad2) | BUMPERS0.2 |
| 37 | Net-(DOWN0-S) | DOWN0.1 (S) |
| 7 | Net-(LEFT0-S) | LEFT0.1 (S) |
| 35 | Net-(RIGHT0-S) | RIGHT0.1 (S) |
| 29 | Net-(SELECT0-S) | SELECT0.1 (S) |
| 31 | Net-(START0-S) | START0.1 (S) |
| 36 | Net-(UP0-S) | UP0.1 (S) |
| 38 | Net-(X0-S) | X0.1 (S) |
| 12 | Net-(Y0-S) | Y0.1 (S) |
| 1 | unconnected-(HEADER0-Pad1) | — |
| 3 | unconnected-(HEADER0-Pad3) | — |
| 4 | unconnected-(HEADER0-Pad4) | — |
| 5 | unconnected-(HEADER0-Pad5) | — |
| 11 | unconnected-(HEADER0-Pad11) | — |
| 13 | unconnected-(HEADER0-Pad13) | — |
| 15 | unconnected-(HEADER0-Pad15) | — |
| 16 | unconnected-(HEADER0-Pad16) | — |
| 17 | unconnected-(HEADER0-Pad17) | — |
| 18 | unconnected-(HEADER0-Pad18) | — |
| 19 | unconnected-(HEADER0-Pad19) | — |
| 21 | unconnected-(HEADER0-Pad21) | — |
| 22 | unconnected-(HEADER0-Pad22) | — |
| 23 | unconnected-(HEADER0-Pad23) | — |
| 24 | unconnected-(HEADER0-Pad24) | — |
| 26 | unconnected-(HEADER0-Pad26) | — |
| 27 | unconnected-(HEADER0-Pad27) | — |
| 28 | unconnected-(HEADER0-Pad28) | — |
| 40 | unconnected-(HEADER0-Pad40) | — |
