# 2 DBarcode Scanner · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Scanner serial

RXI, TXO and SCAN_TRIGGER reach J3. STATUS_OUT comes through Q2 and R1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, J3.11, PWR0.2, Q2.3 (C), R7.2, U1.5 (OUT) |
| 6 | GND | C1.2, C2.2, C3.2, D1.C, D2.C, J2.GND, J2.GND2 (GND), J3.10, Q1.2 (E), R2.1, R3.1, R8.1 and 3 more in the pin evidence |
| 4 | RXI | J3.9 |
| 1 | STATUS_OUT | PWR_LED0.2, R1.1 |
| 5 | TXO | J3.8 |
| 2 | !SCAN_TRIGGER! | C3.1, J3.1, S2.3 (2) |
