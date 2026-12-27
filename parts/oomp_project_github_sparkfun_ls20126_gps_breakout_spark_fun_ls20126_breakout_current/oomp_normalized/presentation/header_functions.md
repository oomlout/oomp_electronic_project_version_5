# Spark Fun LS20126 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · GPIO access

Single GPIO net from the LS20126 board.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO | U1.5 (GPIO) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes EN, GND, RX, TX, VCC, VSTBY · connects to U1 LS20126

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | U1.7 (EN) |
| 1 | GND | U1.1 (GND), U1.10 (GND), U1.9 (GND) |
| 4 | RX | U1.4 (RX) |
| 5 | TX | U1.3 (TX) |
| 3 | VCC | U1.8 (VCC) |
| 6 | VSTBY | U1.2 (VSTBY) |
