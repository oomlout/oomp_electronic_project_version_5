# Adafruit 1.14 inch 240x135 Color TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

TFTCS and SDCS select devices. SCK and MOSI enter U3. CN1 returns MISO_3V. BACKLIGHT feeds R7.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, CN1.4 (SD_VDD), DISP1.10 (VDD), DISP1.12 (LEDA), IC5.3 (VCC), R2.2, R8.2, U2.5 (OUT), U3.1 (VCC) |
| 11 | BACKLIGHT | R7.1, R8.1 |
| 9 | DC | U3.14 (6A) |
| 3 | GND | C1.2, C2.2, C3.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), DISP1.13 (GND), DISP1.8 (GND), IC5.1 (GND), Q1.2 (E), U2.2 (GND), U3.8 (GND) |
| 5 | MISO_3V | CN1.7 (DATA_OUT) |
| 6 | MOSI | U3.7 (3A) |
| 4 | SCK | U3.5 (2A) |
| 10 | SDCS | U3.9 (4A) |
| 7 | TFTCS | U3.3 (1A) |
| 1 | VIN | C2.1, U2.1 (IN), U2.3 (EN) |
| 8 | ~{TFTRST} | IC5.2 (/RESET), R2.1, U3.11 (5A) |
