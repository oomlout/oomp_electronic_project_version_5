# Spark Fun Lipo Charger Basic micro USB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP8 · LiPo battery access

The net named VCC connects to U1 VBAT and the battery connector. GND provides the return.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C4.2, JP1.1 (-), JP9.GND1 (GND), R1.P$1 (1), R4.2, U1.2 (VSS) |
| 2 | VCC | C4.1, JP1.2 (+), U1.3 (VBAT) |
