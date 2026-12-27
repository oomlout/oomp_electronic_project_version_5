# LCD TFT Breakout 1in8 128x160 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · TFT and SD card SPI

U2 passes SCLK, MOSI, MISO, D/C, TE and separate CS lines. LED_PWM drives Q1 directly.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D/!C!_IN | U2.13 (B6) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, J1.6 (GND), JP1.1, Q1.2 (S), U1.P$10 (GND), U1.P$11 (GND), U1.P$12 (GND), U1.P$13 (GND) and 22 more in the pin evidence |
| 3 | LED_PWM | Q1.1 (G), R5.1 |
| 6 | MISO_IN | U2.18 (B3) |
| 5 | MOSI_IN | U2.19 (B2) |
| 4 | SCLK_IN | U2.20 (B1) |
| 10 | SD_!CS!_IN | U2.11 (B8) |
| 7 | TE_IN | U2.14 (B5) |
| 2 | VIN | C1.1, C2.1, R5.2, U2.16 (VCCB), U3.1 (IN), U3.3 (EN) |
| 9 | !CS!_IN | U2.12 (B7) |
