# Adafruit 128x64 OLED Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather OLED control

SCL and SDA serve the OLED. H, I and J carry switch signals alongside reset.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | ADDR0.2, C1.1, C4.2, C5.2, CONN1.2 (V+), IC5.3 (VCC), L1.P$1 (1), OLED1.4 (VDD), OLED1.5 (IM1), OLED1.7 (CS), R1.2, R2.2 and 4 more in the pin evidence |
| 4 | GND | C1.2, C3.2, C4.1, C5.1, C6.1, C7.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC5.1 (GND), OLED1.1 (VSS), OLED1.12 (VSS) and 13 more in the pin evidence |
| 19 | H | SW3.B (S), SW3.B' (S1) |
| 20 | I | R1.1, SW4.B (S), SW4.B' (S1) |
| 21 | J | SW2.B (S), SW2.B' (S1) |
| 18 | SCL | CONN1.4 (SCL), OLED1.10 (SCK/SCL), R7.1 |
| 17 | SDA | CONN1.3 (SDA), OLED1.11 (SDA/MOSI), R4.1 |
| 26 | — | — |
| 28 | — | — |
| 3 | unconnected-(MS1-AREF-Pad3) | — |
| 27 | unconnected-(MS1-EN-Pad27) | — |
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
| 1 | !RESET | SJ1.1, SW1.B (S), SW1.B' (S1) |
