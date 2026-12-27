# Adafruit 1.5 128x128 RGB OLED · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · OLED and SD card SPI

U4 gates 5 and 6 translate the clock and data pair. OCS, SCS, DC and RESET enter U4. SD_CD and SD_DOUT return from CN1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3.3V | C3.2 (P$2), C5.1 (P$1), C7.1 (P$1), C9.1 (P$1), CN1.4 (SD_VDD), L1.P$1 (1), SJ1.2, U1.P$27 (VDDIO), U1.P$4 (VCI), U2.5 (OUT), U3.4 (SHDN), U3.5 (VIN) and 1 more in the pin evidence |
| 3 | DC | U4.3 (1A) |
| 11 | GND | C1.1 (P$1), C2.2 (P$2), C3.1 (P$1), C4.2 (P$2), C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C9.2 (P$2), CN1.6 (GND), CN1.MT1 (GND), CN1.MT2 (GND), D3.C and 10 more in the pin evidence |
| 1 | N$12 | U4.11 (5A) |
| 2 | N$13 | U4.14 (6A) |
| 5 | OCS | U4.7 (3A) |
| 4 | RESET | U4.5 (2A) |
| 6 | SCS | U4.9 (4A) |
| 8 | SD_CD | CN1.CD1 (CARD_DETECT) |
| 7 | SD_DOUT | CN1.7 (DATA_OUT) |
| 10 | VIN | C6.1 (P$1), U2.1 (IN), U2.3 (EN) |
