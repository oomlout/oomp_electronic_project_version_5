# Adafruit Neo Key CHOC Socket Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** SW1 CHOC title versus MX socket

## JP2 · LED data

Connect the LED data path · Exposes NEO_IN, SWITCHC

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | NEO_IN | JP3.3, LED1.4-DIN (DI) |
| 2 | SWITCHC | D1.C, JP1.5, JP3.5, JP4.2 |

## JP4 · LED data

Connect the LED data path · Exposes NEO_OUT, SWITCHC

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | NEO_OUT | JP1.3, LED1.2-DOUT (DO) |
| 2 | SWITCHC | D1.C, JP1.5, JP2.2, JP3.5 |

## JP1 · Key and LED chain output

NEO_OUT carries downstream LED data alongside SWITCHA, SWITCHC, VDD and GND.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, JP3.2, LED1.3-GND (GND) |
| 3 | NEO_OUT | JP4.1, LED1.2-DOUT (DO) |
| 4 | SWITCHA | JP3.4, SW1.2 (P$2) |
| 5 | SWITCHC | D1.C, JP2.2, JP3.5, JP4.2 |
| 1 | VDD | C1.1, JP3.1, LED1.1-VDD (VDD) |

## JP3 · Key and LED chain input

NEO_IN accepts LED data alongside SWITCHA, SWITCHC, VDD and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, JP1.2, LED1.3-GND (GND) |
| 3 | NEO_IN | JP2.1, LED1.4-DIN (DI) |
| 4 | SWITCHA | JP1.4, SW1.2 (P$2) |
| 5 | SWITCHC | D1.C, JP1.5, JP2.2, JP4.2 |
| 1 | VDD | C1.1, JP1.1, LED1.1-VDD (VDD) |
