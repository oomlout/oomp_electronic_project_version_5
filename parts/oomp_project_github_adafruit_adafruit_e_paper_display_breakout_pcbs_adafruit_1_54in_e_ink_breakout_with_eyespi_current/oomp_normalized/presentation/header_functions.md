# Adafruit 1.54in e Ink Breakout with EYESPI · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · E-paper and SRAM SPI

MOSI and SCLK share a buffer. DISPCS, SRAMCS and SDCS select targets. BUSY and MISO return directly. ENABLE reaches U2.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C7.1, C8.1, C15.2, C21.1, EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), U1.1 (T/R), U1.20 (VCC), U2.5 (OUT), U4.7 (#HOLD) and 2 more in the pin evidence |
| 12 | BUSY | EINK1.9 (BUSY), X1.16 (BUSY/TE) |
| 8 | DC | U1.5 (A4), X1.7 (DC) |
| 7 | DISPCS | R5.1, U1.6 (A5), X1.9 (DISP_CS) |
| 13 | ENABLE | R1.1, U2.3 (EN), X1.17 (GPIO1) |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C7.2, C8.2, C15.1, C16.1, C20.2, C21.2, C22.1 and 16 more in the pin evidence |
| 5 | MISO | U4.2 (MISO), X1.6 (MISO), X2.7 (DATA_OUT) |
| 6 | MOSI | U1.7 (A6), X1.5 (MOSI) |
| 11 | RESET | R6.1, U1.2 (A1), X1.8 (RESET) |
| 4 | SCLK | U1.8 (A7), X1.4 (SCK) |
| 10 | SDCS | R2.1, U1.3 (A2), X1.10 (SD_CS) |
| 9 | SRAMCS | R3.1, U1.4 (A3), X1.11 (MEM_CS) |
| 1 | VIN | C20.1, R1.2, R2.2, R3.2, R5.2, R6.2, U2.1 (IN), X1.1 (VCC) |
