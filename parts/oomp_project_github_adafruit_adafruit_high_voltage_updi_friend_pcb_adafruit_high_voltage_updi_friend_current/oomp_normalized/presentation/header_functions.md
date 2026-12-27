# Adafruit High Voltage UPDI Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UPDI programming

Exposes GND, UPDI, VDDIO · connects to X1 JST 3SH / X3 COS4561

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, D1.C, D2.C, R3.1, R4.1, R7.1, U1.3 (GND) and 8 more in the pin evidence |
| 1 | UPDI | X1.1, X3.5 (COM) |
| 2 | VDDIO | C6.1, R2.2, R5.2, SW1.B (P), U1.7 (VCC), X1.2 |
