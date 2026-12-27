# 16x8 mono LED Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather matrix control

SCL and SDA drive the matrix controller alongside VDD and ground.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C3.2, U2.P$1 (VSS) |
| 18 | SCL | R1.2, U2.P$26 (SCL) |
| 17 | SDA | R2.2, U2.P$27 (SDA) |
| 26 | — | — |
| 28 | — | — |
| 2 | VDD | C1.1, C2.1, C3.1, R1.1, R2.1, U2.P$28 (VDD) |
| 3 | unconnected-(MS1-AREF-Pad3) | — |
| 27 | unconnected-(MS1-EN-Pad27) | — |
| 19 | unconnected-(MS1-GPIO5-Pad19) | — |
| 20 | unconnected-(MS1-GPIO6-Pad20) | — |
| 21 | unconnected-(MS1-GPIO9-Pad21) | — |
| 22 | unconnected-(MS1-GPIO10-Pad22) | — |
| 23 | unconnected-(MS1-GPIO11-Pad23) | — |
| 24 | unconnected-(MS1-GPIO12-Pad24) | — |
| 25 | unconnected-(MS1-GPIO13-Pad25) | — |
| 5 | unconnected-(MS1-GPIOA0-Pad5) | — |
| 6 | unconnected-(MS1-GPIOA1-Pad6) | — |
| 7 | unconnected-(MS1-GPIOA2-Pad7) | — |
| 8 | unconnected-(MS1-GPIOA3-Pad8) | — |
| 9 | unconnected-(MS1-GPIOA4-Pad9) | — |
| 10 | unconnected-(MS1-GPIOA5-Pad10) | — |
| 13 | unconnected-(MS1-GPIOMISO-Pad13) | — |
| 12 | unconnected-(MS1-GPIOMOSI-Pad12) | — |
| 14 | unconnected-(MS1-GPIORX-Pad14) | — |
| 11 | unconnected-(MS1-GPIOSCK-Pad11) | — |
| 15 | unconnected-(MS1-GPIOTX-Pad15) | — |
| 16 | unconnected-(MS1-NC-Pad16) | — |
| 1 | unconnected-(MS1-~{RESET}-Pad1) | — |
