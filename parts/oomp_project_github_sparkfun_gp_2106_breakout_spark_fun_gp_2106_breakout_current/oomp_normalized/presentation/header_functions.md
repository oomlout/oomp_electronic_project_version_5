# Spark Fun GP 2106 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes 1PPS, GND, ONOFF, RX, TX, VCC · connects to U1 GP-2106

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 1PPS | U1.1PPS |
| 2 | GND | C1.2, C2.C (-), U1.GND |
| 4 | ONOFF | U1.ONOFF |
| 5 | RX | U1.RX |
| 6 | TX | U1.TX |
| 1 | VCC | C1.1, C2.A (+), U1.VCC |
