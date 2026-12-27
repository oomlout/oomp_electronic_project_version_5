# MAX6675 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Thermocouple readout

CS, DO and CSK reach the MAX6675. CSK is SCK on IC1.5. The net marked VSS reaches VCC on IC1.4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS | IC1.6 (/CS) |
| 5 | CSK | IC1.5 (SCK) |
| 3 | DO | IC1.7 (DO) |
| 1 | GND | C2.2, IC1.1 (GND), IC1.2 (T-), J1.2 |
| 2 | VSS | C2.1, IC1.4 (VCC) |
