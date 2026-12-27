# Adafruit 160x80 TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and SD card SPI

SCK, MOSI and MISO_3V are shared. TFTCS and SDCS provide separate selects beside display controls.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/spi_eleven`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, CN1.4 (SD_VDD), IC5.3 (VCC), R2.2, R8.2, U$2.10 (VDDIO), U$2.11 (VDD), U$2.2 (LEDA), U2.5 (OUT), U3.1 (VCC) |
| 11 | BACKLIGHT | R7.1, R8.1 |
| 9 | DC | U3.14 (6A) |
| 3 | GND | C1.2, C2.2, C3.2, CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), IC5.1 (GND), Q1.2 (E), U$2.1 (GND), U$2.13 (GND), U$2.5 (GND), U2.2 (GND) and 1 more in the pin evidence |
| 5 | MISO_3V | CN1.7 (DATA_OUT) |
| 6 | MOSI | U3.7 (3A) |
| 4 | SCK | U3.5 (2A) |
| 10 | SDCS | U3.9 (4A) |
| 7 | TFTCS | U3.3 (1A) |
| 1 | VIN | C2.1, U2.1 (IN), U2.3 (EN) |
| 8 | ~{TFTRST} | IC5.2 (/RESET), R2.1, U3.11 (5A) |
