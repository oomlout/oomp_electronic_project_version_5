# Adafruit 2.13in Tri Color e Ink Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · E-paper and SRAM SPI

MOSI and SCLK share a buffer. DISPCS, SRAMCS and SDCS select targets. BUSY and MISO return directly. ENABLE reaches U2.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C15.2, C21.1, EINK1.15 (VDDIO), EINK1.16 (VCI), IC1.1 (DIR), IC1.20 (VCC), L1.P$2 (2), U2.5 (OUT), U4.7 (#HOLD), U4.8 (VCC), X1.4 (SD_VDD) |
| 12 | BUSY | EINK1.9 (BUSY) |
| 8 | DC | IC1.5 (A4) |
| 7 | DISPCS | IC1.4 (A3), R5.1 |
| 13 | ENABLE | R1.1, U2.3 (EN) |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C20.2, C21.2, C22.1, C23.1, C24.1 and 11 more in the pin evidence |
| 5 | MISO | U4.2 (MISO), X1.7 (DATA_OUT) |
| 6 | MOSI | IC1.3 (A2) |
| 11 | RESET | IC1.8 (A7), R6.1 |
| 4 | SCLK | IC1.2 (A1) |
| 10 | SDCS | IC1.7 (A6), R2.1 |
| 9 | SRAMCS | IC1.6 (A5), R3.1 |
| 1 | VIN | C20.1, R1.2, R2.2, R3.2, R5.2, R6.2, U2.1 (IN) |
