# Adafruit EYESPI 1.44 inch TFT Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCK and MOSI enter U2. TFTCS and CARDCS select devices. LITE drives Q3 and MISO returns from X1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C4.1, R3.2, TFT2.10 (VCC), TFT2.11 (VCC), TFT2.4 (LEDA), U1.5 (OUT), U2.1 (VCC), X1.4 (SD_VDD) |
| 10 | CARDCS | R2.1, U2.9 (4A), X2.10 (SD_CS) |
| 3 | GND | C1.2, C2.2, C4.2, Q3.2 (S), TFT2.1 (GND), TFT2.13 (GND), TFT2.14 (GND), TFT2.2 (GND), TFT2.5 (GND), U1.2 (GND), U2.8 (GND), X1.6 (SD_VSS) and 5 more in the pin evidence |
| 11 | LITE | Q3.1 (G), R3.1, X2.2 (BACKLITE) |
| 5 | MISO | X1.7 (DATA_OUT), X2.6 (MISO) |
| 6 | MOSI | U2.5 (2A), X2.5 (MOSI) |
| 4 | SCK | U2.3 (1A), X2.4 (SCK) |
| 7 | TFTCS | R1.1, U2.7 (3A), X2.9 (DISP_CS) |
| 9 | TFTDC | U2.11 (5A), X2.7 (DC) |
| 8 | TFTRST | R4.1, U2.14 (6A), X2.8 (RESET) |
| 1 | VIN | C1.1, R1.2, R2.2, R4.2, U1.1 (IN), U1.3 (EN), X2.1 (VCC) |
