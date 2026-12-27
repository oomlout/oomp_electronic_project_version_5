# Dual Port Logging Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Thing Plus I/O

SCLK, PICO and POCI serve storage. RXD0/TXD0 and CS require links. SCL and SDA reach J3.

[Highlight B52](functional_blocks.html#B52) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C2.1, C10.1, Q6.3 (D), Q7.1 (E), R5.2, R30.1 |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.1 and 57 more in the pin evidence |
| 21 | Net-(J4-A3) | JP3.1 |
| 20 | Net-(J4-A4) | JP2.1 |
| 19 | Net-(J4-A5) | JP1.1 |
| 15 | Net-(J4-RX) | TXD0.1 |
| 14 | Net-(J4-TX) | RXD0.1 |
| 17 | PICO | U4.8 (3Y) |
| 16 | POCI | R30.2, U4.1 (1Y) |
| 2 | SCL | J3.3, R19.1, U3.1 ((SCL/SCK/A4)4) |
| 18 | SCLK | U4.11 (4Y) |
| 1 | SDA | J3.4, R18.2, U3.16 ((SDA/PICO/A6)6) |
| 24 | unconnected-(J4-A0-Pad24) | — |
| 23 | unconnected-(J4-A1-Pad23) | — |
| 22 | unconnected-(J4-A2-Pad22) | — |
| 13 | unconnected-(J4-FREE-Pad13) | — |
| 9 | unconnected-(J4-GPIO0-Pad9) | — |
| 8 | unconnected-(J4-GPIO1-Pad8) | — |
| 7 | unconnected-(J4-GPIO2-Pad7) | — |
| 6 | unconnected-(J4-GPIO3-Pad6) | — |
| 5 | unconnected-(J4-GPIO4-Pad5) | — |
| 4 | unconnected-(J4-GPIO5-Pad4) | — |
| 3 | unconnected-(J4-GPIO6-Pad3) | — |
| 26 | unconnected-(J4-NC-Pad26) | — |
| 12 | unconnected-(J4-VBAT-Pad12) | — |
| 10 | unconnected-(J4-VUSB-Pad10) | — |
| 11 | unconnected-(J4-~{EN}-Pad11) | — |
| 28 | unconnected-(J4-~{RESET}-Pad28) | — |
