# Adafruit e Ink Breakout Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · E-paper and SRAM SPI

MOSI and SCLK share a buffer. DISPCS, SRAMCS select targets. BUSY and MISO return directly. ENABLE reaches U2.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C15.2, C21.1, EINK2.15 (VDDIO), EINK2.16 (VCI), L1.P$2 (2), U1.1 (T/R), U1.20 (VCC), U2.5 (OUT), U4.7 (#HOLD), U4.8 (VCC) |
| 11 | BUSY | EINK2.9 (BUSY) |
| 8 | DC | U1.5 (A4) |
| 7 | DISPCS | R5.1, U1.4 (A3) |
| 12 | ENABLE | R1.1, U2.3 (EN) |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C7.1, C15.1, C16.1, C20.2, C21.2, C22.1, C23.1 and 10 more in the pin evidence |
| 5 | MISO | U4.2 (MISO) |
| 6 | MOSI | U1.3 (A2) |
| 10 | RESET | R6.1, U1.8 (A7) |
| 4 | SCLK | U1.2 (A1) |
| 9 | SRAMCS | R3.1, U1.6 (A5) |
| 1 | VIN | C20.1, R1.2, R3.2, R5.2, R6.2, U2.1 (IN) |
