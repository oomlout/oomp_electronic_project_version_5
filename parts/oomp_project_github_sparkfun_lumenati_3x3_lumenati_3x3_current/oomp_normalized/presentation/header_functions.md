# Lumenati 3x3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · LED chain input

CI and DI reach U1 clock and data inputs alongside +5V and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.1 (~_1), C5.1 (~_1), C6.1 (~_1), J2.4 (4_4), U1.3 (GND_3), U2.3 (GND_3), U3.3 (GND_3), U4.3 (GND_3), U5.3 (GND_3) and 4 more in the pin evidence |
| 2 | Net-(U1-DI) | U1.1 (DI_1) |
| 3 | Net-(U1-CI) | U1.2 (CI_2) |
| 4 | +5V | C1.1 (~_1), C2.1 (~_1), C3.1 (~_1), C4.2 (~_2), C5.2 (~_2), C6.2 (~_2), J2.1 (1_1), U1.4 (VCC_4), U2.4 (VCC_4), U3.4 (VCC_4), U4.4 (VCC_4), U5.4 (VCC_4) and 4 more in the pin evidence |

## J2 · LED chain output

CO and DO on U9 provide clock and data for a further LED stage.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1 (~_1), C2.1 (~_1), C3.1 (~_1), C4.2 (~_2), C5.2 (~_2), C6.2 (~_2), J1.4 (4_4), U1.4 (VCC_4), U2.4 (VCC_4), U3.4 (VCC_4), U4.4 (VCC_4), U5.4 (VCC_4) and 4 more in the pin evidence |
| 2 | Net-(U9-CO) | U9.5 (CO_5) |
| 3 | Net-(U9-DO) | U9.6 (DO_6) |
| 4 | GND | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.1 (~_1), C5.1 (~_1), C6.1 (~_1), J1.1 (1_1), U1.3 (GND_3), U2.3 (GND_3), U3.3 (GND_3), U4.3 (GND_3), U5.3 (GND_3) and 4 more in the pin evidence |
