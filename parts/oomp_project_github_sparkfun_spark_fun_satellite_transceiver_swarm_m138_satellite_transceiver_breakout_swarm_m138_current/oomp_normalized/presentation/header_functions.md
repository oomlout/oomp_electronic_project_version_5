# Satellite Transceiver Breakout Swarm M138 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Modem control

GPIO1 and TX/RX control reach U2. VIN and GND supply the board. The RXI and TXO data pair is separate.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.-, C5.-, C6.2, C7.2, C8.2, C9.2, C10.2, D1.2, E1.GND@0 (GND) and 42 more in the pin evidence |
| 3 | GPIO1 | GPIO1.2, U2.42 (GPIO1) |
| 4 | TX/~{RX} | U2.17 (TX/~{RX}) |
| 2 | VIN | C2.1, Q3.1 (E), Q4.3 (D) |
