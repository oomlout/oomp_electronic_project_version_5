# Adafruit 1.9in 320x170 Color IPS TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCK and MOSI feed U1. Select TFTCS or CARDCS. MISO returns directly. LITE controls Q3.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C3.1, C4.1, C5.1, IC2.5 (VOUT), Q2.4 (VDD), R1.8 (2), TFT1.2 (VDD), TFT1.20 (LEDA), TFT1.3 (IM2), TFT1.4 (IM1), U1.1 (VCC) |
| 10 | CARDCS | R1.2 (1), U1.9 (4A), X1.10 (SD_CS) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC2.2 (GND), IC4.1 (GND), Q2.6 (VSS), Q2.MT1 (GND), Q2.MT2 (GND1), Q3.2 (S), TFT1.11 (D0) and 17 more in the pin evidence |
| 11 | LITE | Q3.1 (G), R1.1, X1.2 (BACKLITE) |
| 5 | MISO | Q2.7 (DATA_OUT), TFT1.19 (SDO), X1.6 (MISO) |
| 6 | MOSI | U1.11 (5A), X1.5 (MOSI) |
| 4 | SCK | U1.5 (2A), X1.4 (SCK) |
| 7 | TFTCS | R1.4 (1), U1.3 (1A), X1.9 (DISP_CS) |
| 9 | TFTDC | U1.7 (3A), X1.7 (DC) |
| 8 | TFTRST | IC4.2 (/RESET), R1.3 (1), U1.14 (6A), X1.8 (RESET) |
| 1 | VIN | C1.1, IC2.1 (VIN), IC2.3 (EN), IC4.3 (VCC), R1.5 (2), R1.6 (2), R1.7 (2), X1.1 (VCC) |
