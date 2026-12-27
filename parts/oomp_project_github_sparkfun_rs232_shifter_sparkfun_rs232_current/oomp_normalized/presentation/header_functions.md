# Sparkfun RS232 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes GND, RX, TX, VCC · connects to U2 XN04312 / R1 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C4.A (+), JP1.5, U2.6 (E1) |
| 4 | RX | D4.C, U2.2 (B2) |
| 3 | TX | D5.C, R1.1, U2.1 (C1) |
| 1 | VCC | R1.2, R3.2, R4.2, U2.3 (E2) |
