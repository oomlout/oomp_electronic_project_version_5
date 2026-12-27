# Adafruit AT42 QT1010 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Touch output and LED

OUT is U1 pin 1. SJ1 can link OUT to LEDA. VDD and GND are exposed.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C3.2 (P$2), R2.2, SJ2.3, SW1.G (-), U1.2 (VSS) |
| 1 | LEDA | LED1.A, SJ1.2 |
| 3 | OUT | SJ1.1, U1.1 (OUT) |
| 2 | VDD | C3.1 (P$1), SJ2.1, SJ2.2, U1.5 (VDD), U1.6 (SYNC/MODE) |
