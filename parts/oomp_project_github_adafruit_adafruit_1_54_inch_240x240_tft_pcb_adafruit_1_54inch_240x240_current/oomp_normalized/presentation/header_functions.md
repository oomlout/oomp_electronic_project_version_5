# Adafruit 1.54inch 240x240 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · TFT and SD card SPI

SCK and MOSI feed U1. Select TFTCS or CARDCS. MISO returns directly. LITE controls Q3. TE goes directly to JP2.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C3.1, C4.1, C5.1, IC2.5 (VOUT), Q2.4 (VDD), R3.2, TFT1.1 (LEDA), TFT1.3 (IM2), TFT1.4 (IM1), TFT1.6 (VCI), U1.1 (VCC) |
| 10 | CARDCS | R2.1, U1.9 (4A) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC2.2 (GND), IC4.1 (GND), Q2.6 (VSS), Q2.MT1 (GND), Q2.MT2 (GND1), Q3.2 (S), TFT1.10 (DB4) and 13 more in the pin evidence |
| 11 | LITE | Q3.1 (G), R3.1 |
| 5 | MISO | Q2.7 (DATA_OUT) |
| 6 | MOSI | U1.11 (5A) |
| 4 | SCK | U1.5 (2A) |
| 12 | TE | TFT1.19 (TE) |
| 7 | TFTCS | R1.1, U1.3 (1A) |
| 9 | TFTDC | U1.7 (3A) |
| 8 | TFTRST | IC4.2 (/RESET), R4.1, U1.14 (6A) |
| 1 | VIN | C1.1, IC2.1 (VIN), IC2.3 (EN), IC4.3 (VCC), R1.2, R2.2, R4.2 |
