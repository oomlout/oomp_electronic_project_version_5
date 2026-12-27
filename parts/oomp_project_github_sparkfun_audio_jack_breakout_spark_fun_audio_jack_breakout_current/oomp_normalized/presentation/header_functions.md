# Spark Fun Audio Jack Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Audio jack contacts

Pins 1–5 map to sleeve, ring, ring switch, tip switch and tip. Plug state is unknown.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | U1.SLEEVE |
| 2 | RING | U1.RING |
| 3 | RING_SHUNT | U1.RSH |
| 5 | TIP | U1.TIP |
| 4 | TIP_SHUNT | U1.TSH |
