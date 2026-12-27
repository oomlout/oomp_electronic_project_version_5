# Adafruit Charlie Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather host

SDA and SCL reach U1 with VCC and GND. Verify the USB and VBAT contacts separately.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C4.2, C5.2, R5.5 (2), R5.6 (2), U1.5 (GND), U1.THERMAL (GND) |
| 18 | SCL | R5.1, U1.20 (SCL) |
| 17 | SDA | R5.2 (1), U1.19 (SDA) |
| 26 | — | — |
| 28 | — | — |
| 2 | VCC | C1.1, C4.1, C5.1, R5.7 (2), R5.8 (2), SJ1.2, U1.2 (VCC), U1.3 (SHUTDOWN) |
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
