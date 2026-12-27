# Adafruit EYESPI 2.0 Inch 240x320 IPS TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCLK_5V and MOSI_5V enter U3. SDCS_5V and TFTCS_5V select targets. MISO returns directly. BACKLIGHT controls Q1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C2.1, C3.1, DISP1.3 (LEDA), DISP1.4 (VDD), R5.2, U2.5 (OUT), U3.1 (VCC), X1.4 (SD_VDD) |
| 1 | BACKLIGHT | Q1.1 (G), R5.1, X2.2 (BACKLITE) |
| 9 | GND | C1.2, C2.2, C3.2, DISP1.1 (GND), DISP1.12 (GND), DISP1.5 (GND), DISP1.6 (GND), IC1.1 (GND), Q1.2 (S), U2.2 (GND), U3.8 (GND), X1.6 (SD_VSS) and 5 more in the pin evidence |
| 7 | MISO | X1.7 (DATA_OUT), X2.6 (MISO) |
| 6 | MOSI_5V | U3.5 (2A), X2.5 (MOSI) |
| 4 | RESET_5V | IC1.2 (OUT), R2.1, U3.9 (4A), X2.8 (RESET) |
| 8 | SCLK_5V | U3.3 (1A), X2.4 (SCK) |
| 2 | SDCS_5V | R8.1, U3.14 (6A), X2.10 (SD_CS) |
| 5 | TFTCS_5V | R7.1, U3.7 (3A), X2.9 (DISP_CS) |
| 3 | TFTDC_5V | U3.11 (5A), X2.7 (DC) |
| 11 | VIN | C1.1, IC1.3 (VDD), R2.2, R7.2, R8.2, U2.1 (IN), U2.3 (EN), X2.1 (VCC) |
