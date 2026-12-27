# Adafruit 2.13in Tri Color e Ink Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather e-paper interface

MISO, MOSI and SCLK serve the display, SRAM and card paths. Check the select links.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C15.2, C21.1, EINK1.15 (VDDIO), EINK1.16 (VCI), IC5.3 (VCC), L1.P$2 (2), R1.2, R6.2, R7.2, R8.2, U4.7 (#HOLD) and 2 more in the pin evidence |
| 2B | 3.3V | C1.1, C15.2, C21.1, EINK1.15 (VDDIO), EINK1.16 (VCI), IC5.3 (VCC), L1.P$2 (2), R1.2, R6.2, R7.2, R8.2, U4.7 (#HOLD) and 2 more in the pin evidence |
| 4 | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, D2.C and 10 more in the pin evidence |
| 4B | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, D2.C and 10 more in the pin evidence |
| 19 | H | SJ3.1 |
| 19B | H | SJ3.1 |
| 20 | I | SJ2.1 |
| 20B | I | SJ2.1 |
| 21 | J | SJ1.1 |
| 21B | J | SJ1.1 |
| 22 | K | SJ4.1 |
| 22B | K | SJ4.1 |
| 13 | MISO | U4.2 (MISO), X1.7 (DATA_OUT) |
| 13B | MISO | U4.2 (MISO), X1.7 (DATA_OUT) |
| 12 | MOSI | EINK1.14 (SDIO), U4.5 (MOSI), X1.3 (DATA_IN) |
| 12B | MOSI | EINK1.14 (SDIO), U4.5 (MOSI), X1.3 (DATA_IN) |
| 3 | Net-(MS1-AREF-Pad3) | — |
| 3B | Net-(MS1-AREF-Pad3) | — |
| 27 | Net-(MS1-EN-Pad27) | — |
| 27B | Net-(MS1-EN-Pad27) | — |
| 23 | Net-(MS1-GPIO11-Pad23) | TP1.TP |
| 23B | Net-(MS1-GPIO11-Pad23) | TP1.TP |
| 24 | Net-(MS1-GPIO12-Pad24) | TP2.TP |
| 24B | Net-(MS1-GPIO12-Pad24) | TP2.TP |
| 25 | Net-(MS1-GPIO13-Pad25) | TP5.TP |
| 25B | Net-(MS1-GPIO13-Pad25) | TP5.TP |
| 5 | Net-(MS1-GPIOA0-Pad5) | — |
| 5B | Net-(MS1-GPIOA0-Pad5) | — |
| 6 | Net-(MS1-GPIOA1-Pad6) | TP6.TP |
| 6B | Net-(MS1-GPIOA1-Pad6) | TP6.TP |
| 7 | Net-(MS1-GPIOA2-Pad7) | TP7.TP |
| 7B | Net-(MS1-GPIOA2-Pad7) | TP7.TP |
| 8 | Net-(MS1-GPIOA3-Pad8) | TP8.TP |
| 8B | Net-(MS1-GPIOA3-Pad8) | TP8.TP |
| 9 | Net-(MS1-GPIOA4-Pad9) | TP9.TP |
| 9B | Net-(MS1-GPIOA4-Pad9) | TP9.TP |
| 10 | Net-(MS1-GPIOA5-Pad10) | — |
| 10B | Net-(MS1-GPIOA5-Pad10) | — |
| 14 | Net-(MS1-GPIORX-Pad14) | TP11.TP |
| 14B | Net-(MS1-GPIORX-Pad14) | TP11.TP |
| 18 | Net-(MS1-GPIOSCL-Pad18) | TP3.TP |
| 18B | Net-(MS1-GPIOSCL-Pad18) | TP3.TP |
| 17 | Net-(MS1-GPIOSDA-Pad17) | TP4.TP |
| 17B | Net-(MS1-GPIOSDA-Pad17) | TP4.TP |
| 15 | Net-(MS1-GPIOTX-Pad15) | TP12.TP |
| 15B | Net-(MS1-GPIOTX-Pad15) | TP12.TP |
| 16 | Net-(MS1-NC-Pad16) | TP13.TP |
| 16B | Net-(MS1-NC-Pad16) | TP13.TP |
| 26 | Net-(MS1-USB-Pad26) | — |
| 26B | Net-(MS1-USB-Pad26) | — |
| 28 | Net-(MS1-VBAT-Pad28) | — |
| 28B | Net-(MS1-VBAT-Pad28) | — |
| 1 | RESET | D4.C, SW1.B (S), SW1.B' (S1) |
| 1B | RESET | D4.C, SW1.B (S), SW1.B' (S1) |
| 11 | SCLK | EINK1.13 (SCK), U4.6 (SCLK), X1.5 (SCLK) |
| 11B | SCLK | EINK1.13 (SCK), U4.6 (SCLK), X1.5 (SCLK) |
