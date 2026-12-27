# Lumenati 8 Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · LED chain input

CI and DI reach U1 clock and data inputs alongside +5V and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1 (~_1), C2.1 (~_1), C3.1 (~_1), C4.1 (~_1), J2.4 (4_4), U1.3 (GND_3), U2.3 (GND_3), U3.3 (GND_3), U4.3 (GND_3), U5.3 (GND_3), U6.3 (GND_3), U7.3 (GND_3) and 1 more in the pin evidence |
| 2 | /DI | U1.1 (DI_1) |
| 3 | /CI | U1.2 (CI_2) |
| 4 | +5V | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.2 (~_2), J2.1 (1_1), U1.4 (VCC_4), U2.4 (VCC_4), U3.4 (VCC_4), U4.4 (VCC_4), U5.4 (VCC_4), U6.4 (VCC_4), U7.4 (VCC_4) and 1 more in the pin evidence |

## J2 · LED chain output

CO and DO reach JP1 and JP2 respectively. The clock and data path depends on link configuration.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.2 (~_2), J1.4 (4_4), U1.4 (VCC_4), U2.4 (VCC_4), U3.4 (VCC_4), U4.4 (VCC_4), U5.4 (VCC_4), U6.4 (VCC_4), U7.4 (VCC_4) and 1 more in the pin evidence |
| 2 | /CO | JP1.2 (2_2) |
| 3 | /DO | JP2.2 (2_2) |
| 4 | GND | C1.1 (~_1), C2.1 (~_1), C3.1 (~_1), C4.1 (~_1), J1.1 (1_1), U1.3 (GND_3), U2.3 (GND_3), U3.3 (GND_3), U4.3 (GND_3), U5.3 (GND_3), U6.3 (GND_3), U7.3 (GND_3) and 1 more in the pin evidence |
