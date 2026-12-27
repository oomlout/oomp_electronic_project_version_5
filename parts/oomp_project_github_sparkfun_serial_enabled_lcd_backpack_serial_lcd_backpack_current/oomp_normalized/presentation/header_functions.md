# Serial LCD Backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Serial LCD receive

RX reaches PIC RB2/RX and JP4. No TX contact. VCC and GND supply the backpack.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, IC1.5 (VSS), IC1.6 (VSS), JP1.6, JP2.1, JP4.2, R2.3 (CW), U$1.3 (GND), Y1.2 |
| 1 | RX | IC1.9 (RB2/RX), JP4.1 |
| 3 | VCC | C1.1, IC1.15 (VDD), IC1.16 (VDD), JP1.5, JP4.3, Q1.2 (E), R2.1 (CCW), U$1.2 (VCC) |

## JP1 · LCD control and contrast

E, R/W and RS reach RA0, RA3 and RA1. CONTRAST reaches R2 wiper between VCC and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CONTRAST | R2.2 (WIPER) |
| 1 | E | IC1.19 (RA0/AN0) |
| 6 | GND | C1.2, IC1.5 (VSS), IC1.6 (VSS), JP2.1, JP3.2, JP4.2, R2.3 (CW), U$1.3 (GND), Y1.2 |
| 2 | R/W | IC1.2 (RA3/AN3) |
| 3 | RS | IC1.20 (RA1/AN1) |
| 5 | VCC | C1.1, IC1.15 (VDD), IC1.16 (VDD), JP3.3, JP4.3, Q1.2 (E), R2.1 (CCW), U$1.2 (VCC) |

## JP2 · LCD data and lighting

D4–7 reach RB0, RB1, RB3 and RB4. BL+ comes from Q1 collector. Pin 1 is GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BL+ | Q1.3 (C) |
| 6 | D4 | IC1.7 (RB0/INT) |
| 5 | D5 | IC1.8 (RB1/SDA) |
| 4 | D6 | IC1.10 (RB3) |
| 3 | D7 | IC1.11 (RB4/SCL) |
| 1 | GND | C1.2, IC1.5 (VSS), IC1.6 (VSS), JP1.6, JP3.2, JP4.2, R2.3 (CW), U$1.3 (GND), Y1.2 |
