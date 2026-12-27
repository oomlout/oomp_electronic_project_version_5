# Adafruit LM66200 Ideal Diode Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Dual-input power selection

VIN1, VIN2 and VOUT expose the power path. STATUS and ON provide monitoring and control.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | R2.1, X1.1 (GND), X1.5 (GND) |
| 1 | STATUS | X1.8 (ST) |
| 6 | VIN1 | X1.3 (VIN1) |
| 5 | VIN2 | X1.6 (VIN2) |
| 3 | VOUT | X1.2 (OUT), X1.7 (OUT) |
| 2 | ~{ON} | R2.2, X1.4 (~{ON}) |
