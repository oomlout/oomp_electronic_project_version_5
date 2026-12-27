# 2.8 Inch TFT Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$2 · Arduino display and card I/O

Eight LCD data lines share the rows with control pins. Card signals reuse LCD_DATA4 and LCD_DATA6.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C5.1, IC4.1 (VIN), IC4.3 (EN), PIN3.1, R5.1, RD0.1, VCC0.1, VCC0.2 |
| RESET | /RESET | IC3.9 (A8), IC5.2 (/RESET) |
| 3V | 3V | — |
| D5 | CARDCS_5V | IC3.2 (A1) |
| GND | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN2.1 (DB0), CN2.2 (DB1), CN2.21 (IM3), CN2.22 (DB4), CN2.3 (DB2), CN2.34 (GND), CN2.35 (DB5) and 14 more in the pin evidence |
| GND1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN2.1 (DB0), CN2.2 (DB1), CN2.21 (IM3), CN2.22 (DB4), CN2.3 (DB2), CN2.34 (GND), CN2.35 (DB5) and 14 more in the pin evidence |
| GND2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN2.1 (DB0), CN2.2 (DB1), CN2.21 (IM3), CN2.22 (DB4), CN2.3 (DB2), CN2.34 (GND), CN2.35 (DB5) and 14 more in the pin evidence |
| A3 | LCD_CS_5V | IC3.5 (A4) |
| D8 | LCD_DATA1_5V | IC1.2 (A1) |
| D9 | LCD_DATA2_5V | IC1.3 (A2) |
| D10 | LCD_DATA3_5V | IC1.4 (A3) |
| D11 | LCD_DATA4_5V | IC1.5 (A4) |
| D4 | LCD_DATA5_5V | IC1.6 (A5) |
| D13 | LCD_DATA6_5V | IC1.7 (A6) |
| D6 | LCD_DATA7_5V | CN2.12 (X+), IC1.8 (A7) |
| D7 | LCD_DATA8_5V | CN2.15 (Y-), IC1.9 (A8) |
| A0 | LCD_RD_5V | IC1.1 (DIR), IC3.8 (A7), RD0.2 |
| A2 | LCD_RS_5V | CN2.14 (X-), IC3.6 (A5) |
| A1 | LCD_WR_5V | CN2.13 (Y+), IC3.7 (A6) |
| D12 | MISO | U$3.7 (DATA_OUT) |
| D3 | N$7 | PIN3.2 |
| VIN | VIN | — |
| A4 | unconnected-(U$2-PadA4) | — |
| A5 | unconnected-(U$2-PadA5) | — |
| AREF | unconnected-(U$2-PadAREF) | — |
| D0 | unconnected-(U$2-PadD0) | — |
| D1 | unconnected-(U$2-PadD1) | — |
| D2 | unconnected-(U$2-PadD2) | — |
