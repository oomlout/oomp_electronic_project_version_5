# Spark Fun Venus GPS Logger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Clock output + Digital I/O

Exposes GPIO1, GPIO2, GPIO24, PPS, VBAT · connects to U1 VENUS634SMD

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GPIO1 | U1.6 (GPIO1) |
| 4 | GPIO2 | U1.5 (GPIO2) |
| 5 | GPIO24 | JP4.2, U1.8 (GPIO24) |
| 2 | PPS | U1.40 (PPS) |
| 1 | VBAT | JP5.1, U1.18 (VBAT) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RX, TX · connects to U1 VENUS634SMD

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C2.A (+), C4.1, JP5.2, LED3.A, R1.2, U1.2 (VCC), U1.36 (REGEN), U2.1, U3.5 (OUT), U4.3 (WP), U4.7 (HOLD) and 1 more in the pin evidence |
| 1 | GND | C1.2, C2.C (-), C3.2, JP2.1, JP4.1, R2.1, U1.10 (GND), U1.11 (GND), U1.14 (GPIO20), U1.15 (GND), U1.19 (GND), U1.37 (PIO14) and 2 more in the pin evidence |
| 3 | RX | U1.42 (RX) |
| 2 | TX | U1.44 (TX) |
