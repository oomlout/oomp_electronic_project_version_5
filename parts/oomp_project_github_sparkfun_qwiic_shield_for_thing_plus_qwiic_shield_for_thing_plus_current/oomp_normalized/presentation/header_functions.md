# Qwiic Shield for Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Thing Plus bus

SCL and SDA go to Qwiic with 3.3V and GND. Check I2C0 for pull-up continuity.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | I2C0.2, J1.2, J2.2, J3.2, J4.2 |
| 25 | GND | J1.1, J2.1, J3.1, J4.1 |
| 2 | SCL | J1.4, J2.4, J3.4, J4.4, R1.1 |
| 1 | SDA | J1.3, J2.3, J3.3, J4.3, R2.1 |
| 24 | unconnected-(J5-A0-Pad24) | — |
| 23 | unconnected-(J5-A1-Pad23) | — |
| 22 | unconnected-(J5-A2-Pad22) | — |
| 21 | unconnected-(J5-A3-Pad21) | — |
| 20 | unconnected-(J5-A4-Pad20) | — |
| 19 | unconnected-(J5-A5-Pad19) | — |
| 13 | unconnected-(J5-FREE-Pad13) | — |
| 9 | unconnected-(J5-GPIO0-Pad9) | — |
| 8 | unconnected-(J5-GPIO1-Pad8) | — |
| 7 | unconnected-(J5-GPIO2-Pad7) | — |
| 6 | unconnected-(J5-GPIO3-Pad6) | — |
| 5 | unconnected-(J5-GPIO4-Pad5) | — |
| 4 | unconnected-(J5-GPIO5-Pad4) | — |
| 3 | unconnected-(J5-GPIO6-Pad3) | — |
| 16 | unconnected-(J5-MISO-Pad16) | — |
| 17 | unconnected-(J5-MOSI-Pad17) | — |
| 26 | unconnected-(J5-NC-Pad26) | — |
| 15 | unconnected-(J5-RX-Pad15) | — |
| 18 | unconnected-(J5-SCK-Pad18) | — |
| 14 | unconnected-(J5-TX-Pad14) | — |
| 12 | unconnected-(J5-VBAT-Pad12) | — |
| 10 | unconnected-(J5-VUSB-Pad10) | — |
| 11 | unconnected-(J5-~{EN}-Pad11) | — |
| 28 | unconnected-(J5-~{RESET}-Pad28) | — |
