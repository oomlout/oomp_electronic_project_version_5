# Spark Fun Cherry MX Switch Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Shared key and LED contacts

LEDA and SWITCH1 repeat one side of each circuit for interconnection.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | LEDA | JP1.4, JP3.2, JP4.2, JP5.2, JP6.4, R1.P$1 (1), SJ1.1 |
| 1 | SWITCH1 | JP1.2, JP3.1, JP4.1, JP5.1, JP6.2, S1.S1 |

## JP3 · Shared key and LED contacts

LEDA and SWITCH1 repeat one side of each circuit for interconnection.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | LEDA | JP1.4, JP2.2, JP4.2, JP5.2, JP6.4, R1.P$1 (1), SJ1.1 |
| 1 | SWITCH1 | JP1.2, JP2.1, JP4.1, JP5.1, JP6.2, S1.S1 |

## JP4 · Shared key and LED contacts

LEDA and SWITCH1 repeat one side of each circuit for interconnection.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | LEDA | JP1.4, JP2.2, JP3.2, JP5.2, JP6.4, R1.P$1 (1), SJ1.1 |
| 1 | SWITCH1 | JP1.2, JP2.1, JP3.1, JP5.1, JP6.2, S1.S1 |

## JP5 · Shared key and LED contacts

LEDA and SWITCH1 repeat one side of each circuit for interconnection.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | LEDA | JP1.4, JP2.2, JP3.2, JP4.2, JP6.4, R1.P$1 (1), SJ1.1 |
| 1 | SWITCH1 | JP1.2, JP2.1, JP3.1, JP4.1, JP6.2, S1.S1 |

## JP1 · Key switch and LED

SWITCH1 and SWITCH2 expose the key contacts. LEDA and LEDC reach the LED.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | LEDA | JP2.2, JP3.2, JP4.2, JP5.2, JP6.4, R1.P$1 (1), SJ1.1 |
| 3 | LEDC | JP6.3, S1.K (C) |
| 2 | SWITCH1 | JP2.1, JP3.1, JP4.1, JP5.1, JP6.2, S1.S1 |
| 1 | SWITCH2 | D1.C, JP6.1, SJ2.2 |

## JP6 · Key switch and LED

SWITCH1 and SWITCH2 expose the key contacts. LEDA and LEDC reach the LED.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | LEDA | JP1.4, JP2.2, JP3.2, JP4.2, JP5.2, R1.P$1 (1), SJ1.1 |
| 3 | LEDC | JP1.3, S1.K (C) |
| 2 | SWITCH1 | JP1.2, JP2.1, JP3.1, JP4.1, JP5.1, S1.S1 |
| 1 | SWITCH2 | D1.C, JP1.1, SJ2.2 |
