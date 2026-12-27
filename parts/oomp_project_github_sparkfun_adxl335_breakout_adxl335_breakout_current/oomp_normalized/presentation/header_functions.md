# ADXL335 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## SL1 · Acceleration and self-test

Pins 1–6 carry ST, ZOUT, YOUT, XOUT, GND and VCC. Each axis has its own 100 nF shunt capacitor.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.1, C2.2, C3.2, C4.2, U$4.3 (COM), U$4.5 (COM), U$4.6 (COM), U$4.7 (COM) |
| 1 | ST | U$4.2 (ST) |
| 6 | VCC | C2.1, U$4.14 (VS), U$4.15 (VS) |
| 4 | XOUT | C4.1, U$4.12 (XOUT) |
| 3 | YOUT | C3.1, U$4.10 (YOUT) |
| 2 | ZOUT | C1.2, U$4.8 (ZOUT) |
