# Adafruit 96x64 RGB OLED Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · OLED and SD card SPI

LCD_CS_5V and SD_CS_5V select devices. U2 buffers SCK_5V and MOSI_5V. SD_CD and SD_DOUT return from CN1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DC_5V | U2.5 (2A) |
| 10 | GND | C1.2 (P$2), C3.2 (P$2), C4.2 (P$2), C5.2 (P$2), C8.2 (P$2), CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), IC1.2 (GND), LCD1.2 (VSS), LCD1.5 (BS1), LCD1.6 (BS2) and 4 more in the pin evidence |
| 7 | LCD_CS_5V | U2.11 (5A) |
| 3 | MOSI_5V | U2.9 (4A) |
| 6 | RESET_5V | U2.3 (1A) |
| 4 | SCK_5V | U2.7 (3A) |
| 1 | SD_CD | CN1.CD1 (CARD_DETECT) |
| 8 | SD_CS_5V | U2.14 (6A) |
| 2 | SD_DOUT | CN1.7 (DATA_OUT) |
| 9 | V+ | C1.1 (P$1), IC1.1 (VIN), IC1.3 (EN), L1.P$1 (1), U1.4 (SHDN), U1.5 (VIN) |
