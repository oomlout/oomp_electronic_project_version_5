# Spark Fun QRE1113 Line Sensor Breakout Digital · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Reflectance timing node

Pin 2 reaches the collector via R2. C1 ties the timing node capacitively to VCC. Pins 1 and 3 carry VCC and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | U1.2 (K), U1.4 (E) |
| 2 | OUT | R2.2 |
| 1 | VCC | C1.1, R1.2 |
