# GA1 A1 S202 WP · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Light sensor output

Read the junction between U1 IO and R1 on pin 2. VCC and GND complete the row.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2 (P$2), R1.1, U1.1 (GND), U1.2 (GND) |
| 2 | Net-(U1-IO) | R1.2, U1.3 (IO) |
| 1 | VCC | C1.1 (P$1), U1.4 (VCC) |
