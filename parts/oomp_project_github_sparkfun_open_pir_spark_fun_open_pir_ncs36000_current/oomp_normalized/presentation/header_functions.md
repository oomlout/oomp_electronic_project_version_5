# Spark Fun Open PIR NCS36000 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · PIR analog and motion outputs

A_OUT reaches U1 OP2_O and OUT reaches the separate motion output. J2 repeats both signals, VCC and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A_OUT | C4.2, J2.1, R4.1 (CCW), U1.1 (OP2_O) |
| 3 | GND | C5.2, C6.2, C7.2, J2.3, R1.1, R5.1, S1.3 (S), SJ1.2, U1.7 (VSS), U2.G |
| 4 | OUT | J2.4, U1.8 (OUT) |
| 2 | VCC | D1.A, J2.2, R7.2 (WIPER), R7.3 (CW), TP2.P$1 (1), U1.14 (VDD) |
