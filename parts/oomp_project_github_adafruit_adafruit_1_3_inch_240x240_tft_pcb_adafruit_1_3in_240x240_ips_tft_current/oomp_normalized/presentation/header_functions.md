# Adafruit 1.3in 240x240 IPS TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCK and MOSI feed U1. Select TFTCS or CARDCS. MISO returns directly. BACKLIGHT controls Q3. TE goes directly to TP1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C4.1, DISPLAY1.1 (LEDA), DISPLAY1.4 (VDD), DISPLAY1.5 (VDDIO), DISPLAY1.6 (IM1/2), IC2.5 (VOUT), Q2.4 (VDD), R3.2, U1.1 (VCC) |
| 11 | BACKLIGHT | Q3.1 (G), R3.1 |
| 10 | CARDCS | R2.1, U1.14 (6A) |
| 3 | GND | C1.2, C2.2, C4.2, DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 10 more in the pin evidence |
| 5 | MISO | Q2.7 (DATA_OUT) |
| 6 | MOSI | U1.9 (4A) |
| 8 | RESET | IC4.2 (/RESET), R4.1, U1.3 (1A) |
| 4 | SCK | U1.7 (3A) |
| 7 | TFTCS | R1.1, U1.5 (2A) |
| 9 | TFTDC | U1.11 (5A) |
| 1 | VIN | C1.1, IC2.1 (VIN), IC2.3 (EN), IC4.3 (VCC), R1.2, R2.2, R4.2 |
