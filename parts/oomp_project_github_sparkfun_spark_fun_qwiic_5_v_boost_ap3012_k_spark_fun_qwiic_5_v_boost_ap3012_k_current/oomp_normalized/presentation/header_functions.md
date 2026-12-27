# SparkFun Qwiic 5V Boost - AP3012K · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C and control

HV_SCL and HV_SDA reach the translated bus alongside SHDN and both rails.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), JP3.3 (C), L1.1, Q1.1 (G), Q2.1 (G), R6.2, U5.5 (IN) |
| 5 | 5V | C2.1, D2.1 (K), JP3.1 (A), R1.2 |
| 1 | GND | C1.2, C2.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), R2.2, U5.2 (GND) |
| 4 | HV_SCL | Q1.3 (D), R8.2 |
| 3 | HV_SDA | Q2.3 (D), R7.2 |
| 6 | ~{SHDN} | R6.1, U5.4 (~{SHDN}) |
