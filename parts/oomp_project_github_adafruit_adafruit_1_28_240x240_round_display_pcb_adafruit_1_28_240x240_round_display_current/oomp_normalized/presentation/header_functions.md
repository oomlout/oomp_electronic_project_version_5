# Adafruit 1.28 240x240 Round Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCK and MOSI feed U1. Select TFTCS or CARDCS. MISO returns directly. LITE controls Q3.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C3.1, C4.1, C5.1, DISP1.3 (LEDA), DISP1.4 (VDD), R3.2, U1.1 (VCC), U2.5 (OUT), X2.4 (SD_VDD) |
| 10 | CARDCS | R2.1, U1.9 (4A), X1.10 (SD_CS) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, DISP1.1 (GND), DISP1.12 (GND), DISP1.5 (GND), DISP1.6 (GND), IC4.1 (GND), Q3.2 (S), U1.8 (GND) and 7 more in the pin evidence |
| 11 | LITE | Q3.1 (G), R3.1, X1.2 (BACKLITE) |
| 5 | MISO | X1.6 (MISO), X2.7 (DATA_OUT) |
| 6 | MOSI | U1.11 (5A), X1.5 (MOSI) |
| 4 | SCK | U1.5 (2A), X1.4 (SCK) |
| 7 | TFTCS | R1.1, U1.3 (1A), X1.9 (DISP_CS) |
| 9 | TFTDC | U1.7 (3A), X1.7 (DC) |
| 8 | TFTRST | IC4.2 (/RESET), R4.1, U1.14 (6A), X1.8 (RESET) |
| 1 | VIN | C1.1, IC4.3 (VCC), R1.2, R2.2, R4.2, U2.1 (IN), U2.3 (EN), X1.1 (VCC) |
