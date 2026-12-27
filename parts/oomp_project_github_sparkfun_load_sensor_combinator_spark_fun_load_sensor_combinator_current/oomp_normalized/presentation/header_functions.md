# Spark Fun Load Sensor Combinator · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Lower left bridge corner

Pins 1/2 pair with JP1.1 and JP4.2. Pin 3 takes A+ to JP5 and JP6.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A+ | JP5.4, JP6.5 |
| 1 | Net-(JP1-Pad1) | JP1.1 |
| 2 | Net-(JP3-Pad2) | JP4.2 |

## JP4 · Lower right bridge corner

Pins 1/2 pair with JP2.1 and JP3.2. Pin 3 takes E+ to JP5 and JP6.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | E+ | JP5.1, JP6.8 |
| 1 | Net-(JP2-Pad1) | JP2.1 |
| 2 | Net-(JP3-Pad2) | JP3.2 |

## JP7 · Temperature connection

GND, TEMP_DAT and 5V run to JP6 pins 1–3. No local temperature device is shown.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | JP6.3 |
| 1 | GND | JP6.1 |
| 2 | TEMP_DAT | JP6.2 |

## JP5 · Bridge excitation and signal

Pins 1–4 carry E+, E−, A− and A+ to JP6 and the corner headers. Pin 5 is open.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | A+ | JP3.3, JP6.5 |
| 3 | A- | JP2.3, JP6.4 |
| 1 | E+ | JP4.3, JP6.8 |
| 2 | E- | JP1.3, JP6.7 |
| 5 | unconnected-(JP5-Pad5) | — |

## JP1 · Upper left bridge corner

Pins 1/2 pair with JP3.1 and JP2.2. Pin 3 takes E− to JP5 and JP6.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | E- | JP5.2, JP6.7 |
| 1 | Net-(JP1-Pad1) | JP3.1 |
| 2 | Net-(JP1-Pad2) | JP2.2 |

## JP2 · Upper right bridge corner

Pins 1/2 pair with JP4.1 and JP1.2. Pin 3 takes A− to JP5 and JP6.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A- | JP5.3, JP6.4 |
| 2 | Net-(JP1-Pad2) | JP1.2 |
| 1 | Net-(JP2-Pad1) | JP4.1 |
