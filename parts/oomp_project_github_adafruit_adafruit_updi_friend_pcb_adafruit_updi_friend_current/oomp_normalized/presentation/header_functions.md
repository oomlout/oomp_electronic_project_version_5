# Adafruit UPDI Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UPDI target interface

Pin 1 reaches RXD at U1.9 and R8. VDDIO and ground provide the target reference.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, D2.C, R1.2, R3.1, R4.1, U1.3 (GND), U2.2 (GND), X1.3 and 4 more in the pin evidence |
| 1 | RXD | R8.2, U1.9 (RXD), X1.1 |
| 2 | VDDIO | C6.1, R2.2, SW1.B (P), U1.7 (VCC), X1.2 |
