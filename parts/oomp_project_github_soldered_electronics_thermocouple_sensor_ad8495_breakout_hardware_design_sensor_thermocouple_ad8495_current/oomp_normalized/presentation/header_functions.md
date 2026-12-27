# AD8495 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · Thermocouple amplifier output

Pin 1 joins U2 OUT and SEN. Pin 2 is GND. Pin 3 feeds VCC through L1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.1, C4.2, R1.1, U1.3 (A), U2.3 (-Vs) |
| 3 | Net-(K2-Pad3) | L1.1 |
| 1 | Net-(U2-OUT) | U2.5 (SEN), U2.6 (OUT) |
