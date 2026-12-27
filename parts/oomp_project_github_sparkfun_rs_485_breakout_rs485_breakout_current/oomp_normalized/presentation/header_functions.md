# RS485 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Resolve R4 termination value 220 against the 22OHM symbol.

## JP3 · RS-485 bus

Exposes A, B, GND · connects to JP2 M03SCREW / JP4 RJ45-8PTH

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A | JP2.2, JP4.8, R4.1, U2.6 (A) |
| 3 | B | JP2.3, JP4.7, R4.2, U2.7 (B) |
| 1 | GND | C3.2, JP2.1, JP4.4, JP4.5, JP9.5, LED3.C, U2.5 (GND) |

## JP1 · Spare RJ45 contacts

These four pins reach JP4 pins 1, 2, 3 and 6. The RS-485 A and B lines are on JP3.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 1 | JP4.1 |
| 3 | 2 | JP4.2 |
| 2 | 3 | JP4.3 |
| 1 | 5 | JP4.6 |

## JP9 · UART serial

Connect serial transmit and receive lines · Exposes GND, RTS, RX-I, TX-O, VCC · connects to U2 RS485SOIC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C3.2, JP2.1, JP3.1, JP4.4, JP4.5, LED3.C, U2.5 (GND) |
| 4 | RTS | R3.2, U2.2 (/RE), U2.3 (DE) |
| 2 | RX-I | U2.4 (DI) |
| 3 | TX-O | U2.1 (RO) |
| 1 | VCC | C3.1, U2.8 (VCC) |
