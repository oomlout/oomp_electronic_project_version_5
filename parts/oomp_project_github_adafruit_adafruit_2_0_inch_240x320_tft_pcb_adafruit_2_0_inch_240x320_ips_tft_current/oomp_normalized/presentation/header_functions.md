# Adafruit 2.0 inch 240x320 IPS TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCLK_5V and MOSI_5V enter U3. SDCS_5V and LCDCS_5V select targets. MISO returns directly. BACKLIGHT controls Q1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C2.1, C3.1, CN1.4 (SD_VDD), DISP1.3 (LEDA), DISP1.4 (VDD), R5.2, U2.5 (OUT), U3.1 (VCC) |
| 1 | BACKLIGHT | Q1.1 (G), R5.1 |
| 3 | DC_5V | U3.11 (5A) |
| 9 | GND | C1.2, C2.2, C3.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), DISP1.1 (GND), DISP1.12 (GND), DISP1.5 (GND), DISP1.6 (GND), IC4.1 (GND), Q1.2 (S) and 2 more in the pin evidence |
| 5 | LCDCS_5V | R7.1, U3.7 (3A) |
| 7 | MISO | CN1.7 (DATA_OUT) |
| 6 | MOSI_5V | U3.5 (2A) |
| 4 | RESET_5V | IC4.2 (/RESET), R2.1, U3.9 (4A) |
| 8 | SCLK_5V | U3.3 (1A) |
| 2 | SDCS_5V | R8.1, U3.14 (6A) |
| 11 | VIN | C1.1, IC4.3 (VCC), R2.2, R7.2, R8.2, U2.1 (IN), U2.3 (EN) |
