# Adafruit AD849x Thermo · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Amplified output

Pin 3 takes VOUT. Pin 1 feeds VCC via FB1. Pins 2 and 4 are ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.1, C2.2, C4.1, D1.3 (A), R3.1, U1.3 (VS-) |
| 4 | GND | C1.1, C2.2, C4.1, D1.3 (A), R3.1, U1.3 (VS-) |
| 1 | Net-(FB1-P$2) | FB1.2 (P$2) |
| 3 | VOUT | U1.5 (SENSE), U1.6 (OUT) |
