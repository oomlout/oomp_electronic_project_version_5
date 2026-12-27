# Adafruit 1.3in 240x240 IPS TFT EYESPI · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCK and MOSI feed U1. Select TFTCS or CARDCS. MISO returns directly. BACKLIGHT controls Q3. TE goes directly to TP1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C4.1, DISPLAY1.1 (LEDA), DISPLAY1.4 (VDD), DISPLAY1.5 (VDDIO), DISPLAY1.6 (IM1/2), R1.8 (2), U1.1 (VCC), U2.5 (OUT), X2.4 (SD_VDD) |
| 11 | BACKLIGHT | Q3.1 (G), R1.1, X1.2 (BACKLITE) |
| 10 | CARDCS | R1.2 (1), U1.14 (6A), X1.10 (SD_CS) |
| 3 | GND | C1.2, C2.2, C4.2, DISPLAY1.11 (RD), DISPLAY1.13 (D0), DISPLAY1.14 (D1), DISPLAY1.15 (D2), DISPLAY1.16 (D3), DISPLAY1.17 (D4), DISPLAY1.18 (D5), DISPLAY1.19 (D6), DISPLAY1.20 (D7) and 13 more in the pin evidence |
| 5 | MISO | X1.6 (MISO), X2.7 (DATA_OUT) |
| 6 | MOSI | U1.9 (4A), X1.5 (MOSI) |
| 8 | RESET | IC1.2 (OUT), R1.4 (1), U1.3 (1A), X1.8 (RESET) |
| 4 | SCK | U1.7 (3A), X1.4 (SCK) |
| 7 | TFTCS | R1.3 (1), U1.5 (2A), X1.9 (DISP_CS) |
| 9 | TFTDC | U1.11 (5A), X1.7 (DC) |
| 1 | VIN | C1.1, IC1.3 (VDD), R1.5 (2), R1.6 (2), R1.7 (2), U2.1 (IN), U2.3 (EN), X1.1 (VCC) |
