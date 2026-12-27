# Myo Ware Cable Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Raw row

RAW, SHIELD and GND pass between these two rows.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | JP2.3, JP5.2, JP6.2 |
| 1 | RAW | JP2.1 |
| 2 | SHIELD | JP2.2 |

## JP2 · Raw row

RAW, SHIELD and GND pass between these two rows.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | JP1.3, JP5.2, JP6.2 |
| 1 | RAW | JP1.1 |
| 2 | SHIELD | JP1.2 |

## JP4 · Sensor cable

Pins 1, 2 and 3 reach RIGHT, LEFT and SLEEVE as VREF, END and MID.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | END | JP3.TIP (LEFT) |
| 3 | MID | JP3.SLEEVE |
| 1 | VREF | JP3.RING (RIGHT) |

## JP5 · Signal row

VCC, GND and SIG pass between these two rows.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | JP1.3, JP2.3, JP6.2 |
| 3 | SIG | JP6.3 |
| 1 | VCC | JP6.1 |

## JP6 · Signal row

VCC, GND and SIG pass between these two rows.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | JP1.3, JP2.3, JP5.2 |
| 3 | SIG | JP5.3 |
| 1 | VCC | JP5.1 |
