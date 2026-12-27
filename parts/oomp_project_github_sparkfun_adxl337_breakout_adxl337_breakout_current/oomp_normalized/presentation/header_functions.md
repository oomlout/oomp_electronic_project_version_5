# ADXL337 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Acceleration and self-test

Pins 1–6 carry GND, 3.3V, X, Y, Z and ST. Each axis has its own 10 nF shunt capacitor.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, U1.14 (VS), U1.15 (VS) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, U1.6 (GND), U1.7 (GND) |
| 6 | ST | U1.2 (ST) |
| 3 | X | C1.1, U1.5 (XOUT) |
| 4 | Y | C2.1, U1.4 (YOUT) |
| 5 | Z | C3.1, U1.16 (ZOUT) |
