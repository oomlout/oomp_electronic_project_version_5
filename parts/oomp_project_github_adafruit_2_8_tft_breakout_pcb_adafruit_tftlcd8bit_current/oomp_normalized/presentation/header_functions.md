# Adafruit tftlcd8bit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## UNK1X20BREAKOUT0 · Parallel TFT and touch

LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C5.1, IC1.1 (VIN), IC1.3 (EN), UNK2X10BREAKOUT0.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN1.1 (DB0), CN1.2 (DB1), CN1.21 (IM3), CN1.22 (DB4), CN1.3 (DB2), CN1.34 (GND), CN1.35 (DB5) and 11 more in the pin evidence |
| 3 | LCD_CS_5V | IC3.5 (A4), UNK2X10BREAKOUT0.3 |
| 13 | LCD_DATA1_5V | IC2.2 (A1), UNK2X10BREAKOUT0.13 |
| 14 | LCD_DATA2_5V | IC2.3 (A2), UNK2X10BREAKOUT0.14 |
| 15 | LCD_DATA3_5V | IC2.4 (A3), UNK2X10BREAKOUT0.15 |
| 16 | LCD_DATA4_5V | IC2.5 (A4), UNK2X10BREAKOUT0.16 |
| 17 | LCD_DATA5_5V | IC2.6 (A5), UNK2X10BREAKOUT0.17 |
| 18 | LCD_DATA6_5V | IC2.7 (A6), UNK2X10BREAKOUT0.18 |
| 19 | LCD_DATA7_5V | IC2.8 (A7), UNK2X10BREAKOUT0.19 |
| 20 | LCD_DATA8_5V | IC2.9 (A8), UNK2X10BREAKOUT0.20 |
| 8 | LCD_LITE | R5.1, UNK2X10BREAKOUT0.8 |
| 6 | LCD_RD_5V | IC2.1 (DIR), IC3.8 (A7), UNK2X10BREAKOUT0.6 |
| 7 | LCD_RST_5V | IC3.9 (A8), UNK2X10BREAKOUT0.7 |
| 4 | LCD_RS_5V | IC3.6 (A5), UNK2X10BREAKOUT0.4 |
| 5 | LCD_WR_5V | IC3.7 (A6), UNK2X10BREAKOUT0.5 |
| 9 | LCD_X+ | CN1.12 (X+), UNK2X10BREAKOUT0.9 |
| 11 | LCD_X- | CN1.14 (X-), UNK2X10BREAKOUT0.11 |
| 10 | LCD_Y+ | CN1.13 (Y+), UNK2X10BREAKOUT0.10 |
| 12 | LCD_Y- | CN1.15 (Y-), UNK2X10BREAKOUT0.12 |

## UNK2X10BREAKOUT0 · Parallel TFT and touch

LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C5.1, IC1.1 (VIN), IC1.3 (EN), UNK1X20BREAKOUT0.2 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CN1.1 (DB0), CN1.2 (DB1), CN1.21 (IM3), CN1.22 (DB4), CN1.3 (DB2), CN1.34 (GND), CN1.35 (DB5) and 11 more in the pin evidence |
| 3 | LCD_CS_5V | IC3.5 (A4), UNK1X20BREAKOUT0.3 |
| 13 | LCD_DATA1_5V | IC2.2 (A1), UNK1X20BREAKOUT0.13 |
| 14 | LCD_DATA2_5V | IC2.3 (A2), UNK1X20BREAKOUT0.14 |
| 15 | LCD_DATA3_5V | IC2.4 (A3), UNK1X20BREAKOUT0.15 |
| 16 | LCD_DATA4_5V | IC2.5 (A4), UNK1X20BREAKOUT0.16 |
| 17 | LCD_DATA5_5V | IC2.6 (A5), UNK1X20BREAKOUT0.17 |
| 18 | LCD_DATA6_5V | IC2.7 (A6), UNK1X20BREAKOUT0.18 |
| 19 | LCD_DATA7_5V | IC2.8 (A7), UNK1X20BREAKOUT0.19 |
| 20 | LCD_DATA8_5V | IC2.9 (A8), UNK1X20BREAKOUT0.20 |
| 8 | LCD_LITE | R5.1, UNK1X20BREAKOUT0.8 |
| 6 | LCD_RD_5V | IC2.1 (DIR), IC3.8 (A7), UNK1X20BREAKOUT0.6 |
| 7 | LCD_RST_5V | IC3.9 (A8), UNK1X20BREAKOUT0.7 |
| 4 | LCD_RS_5V | IC3.6 (A5), UNK1X20BREAKOUT0.4 |
| 5 | LCD_WR_5V | IC3.7 (A6), UNK1X20BREAKOUT0.5 |
| 9 | LCD_X+ | CN1.12 (X+), UNK1X20BREAKOUT0.9 |
| 11 | LCD_X- | CN1.14 (X-), UNK1X20BREAKOUT0.11 |
| 10 | LCD_Y+ | CN1.13 (Y+), UNK1X20BREAKOUT0.10 |
| 12 | LCD_Y- | CN1.15 (Y-), UNK1X20BREAKOUT0.12 |
