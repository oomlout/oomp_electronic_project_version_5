# Spark Fun VKey Voltage Keypad · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Keypad voltage output

Pin 2 carries VOUT via R4 from the keypad readout circuit. Pins 1 and 3 carry GND and 5V.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C1.1, D1.2 (A), R2.2, U1.8 (+V) |
| 1 | GND | C1.2, R1.1, R3.1, R16.1, S13.P1 (P$1), S14.P1 (P$1), S15.P1 (P$1), S16.P1 (P$1), U1.4 (GND) |
| 2 | VOUT | R4.2 |
