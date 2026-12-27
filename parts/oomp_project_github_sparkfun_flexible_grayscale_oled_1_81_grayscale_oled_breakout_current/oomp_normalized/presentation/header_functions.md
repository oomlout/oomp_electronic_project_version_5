# 1.81 Grayscale OLED Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · OLED serial control

SCLK_HIGH and SDIN_HIGH pass U3 together with CS and RES. VIN feeds U1 and U2.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.1, C8.2, C9.2, C10.2, C11.2, DS1.2 (VLSS) and 7 more in the pin evidence |
| 2 | SCLK_HIGH | U3.11 (B3) |
| 3 | SDIN_HIGH | U3.13 (B1) |
| 6 | VIN | C1.1, C8.1, C11.1, L1.P$1 (1), U1.4 (~{SHDN}), U1.5 (VIN), U2.1 (IN), U2.3 (EN), U3.14 (VCCB) |
| 1 | ~{CS}_HIGH | U3.10 (B4) |
| 4 | ~{RES}_HIGH | U3.12 (B2) |
