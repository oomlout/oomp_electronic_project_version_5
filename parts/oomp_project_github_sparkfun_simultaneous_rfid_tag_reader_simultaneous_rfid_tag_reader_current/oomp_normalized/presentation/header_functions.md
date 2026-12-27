# Simultaneous RFID Tag Reader · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Digital I/O

Connect external digital inputs or outputs · Exposes ENABLE, GND, GPIO1 · connects to U2 TXB0104

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ENABLE | U2.11 (B3) |
| 3 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C2.2, C3.2, C4.2, C9.2, C12.2, D1.C, E1.GND@1 (GND), E1.GND@2 (GND), E1.GND@3 (GND) and 32 more in the pin evidence |
| 2 | GPIO1 | U2.10 (B4) |

## J2 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO · connects to S1 Serial Select / U2 TXB0104

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C2.2, C3.2, C4.2, C9.2, C12.2, D1.C, E1.GND@1 (GND), E1.GND@2 (GND), E1.GND@3 (GND) and 32 more in the pin evidence |
| 3 | Net-(J2-Pad3) | JP1.2 |
| 4 | RXI | S1.5, U2.12 (B2) |
| 5 | TXO | S1.2, U2.13 (B1) |
| 2 | unconnected-(J2-Pad2) | — |
| 6 | unconnected-(J2-Pad6) | — |

## J7 · RFID module GPIO

GPIO2-LV through GPIO4-LV are on the low-voltage side of the circuit.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GPIO2-LV | U4.13 (GPIO2) |
| 2 | GPIO3-LV | U4.14 (GPIO3) |
| 1 | GPIO4-LV | U4.15 (GPIO4) |
