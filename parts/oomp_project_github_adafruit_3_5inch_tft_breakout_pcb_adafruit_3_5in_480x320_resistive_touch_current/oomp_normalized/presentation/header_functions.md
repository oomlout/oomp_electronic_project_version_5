# Adafruit 3.5in 480x320 Resistive Touch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Parallel TFT and touch

Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.1, C5.1, C16.1, IC1.1 (VIN), IC1.3 (EN), JP2.2, L1.P$1 (1), U3.5 (VIN) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, IC1.2 (GND), IC2.19 (G), IC2.10 (GND), IC3.19 (G) and 15 more in the pin evidence |
| 3 | LCD_CS_5V | IC3.5 (A4), JP2.7 |
| 13 | LCD_DATA0_5V | IC2.2 (A1) |
| 14 | LCD_DATA1_5V | IC2.3 (A2) |
| 15 | LCD_DATA2_5V | IC2.4 (A3) |
| 16 | LCD_DATA3_5V | IC2.5 (A4) |
| 17 | LCD_DATA4_5V | IC2.6 (A5) |
| 18 | LCD_DATA5_5V | IC2.7 (A6) |
| 19 | LCD_DATA6_5V | IC2.8 (A7) |
| 20 | LCD_DATA7_5V | IC2.9 (A8) |
| 8 | LCD_LITE | D4.C, JP2.10 |
| 6 | LCD_RD_5V | IC2.1 (DIR), IC3.8 (A7), R12.2 |
| 7 | LCD_RST_5V | IC3.9 (A8), IC4.2 (/RESET), JP2.9, R6.1 |
| 4 | LCD_RS_5V | IC3.6 (A5), JP2.8 |
| 5 | LCD_WR_5V | IC3.7 (A6), JP2.4 |
| 9 | LCD_X+ | JP2.12, X2.46 (XL) |
| 11 | LCD_X- | JP2.14, X2.44 (XR) |
| 10 | LCD_Y+ | JP2.11, X2.47 (YU) |
| 12 | LCD_Y- | JP2.13, X2.45 (YD) |

## JP2 · TFT, SD card and touch

LCD_WR clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.1, C5.1, C16.1, IC1.1 (VIN), IC1.3 (EN), JP1.2, L1.P$1 (1), U3.5 (VIN) |
| 20 | CARDDET | X1.CD2 (CARD_DETECT1) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, IC1.2 (GND), IC2.19 (G), IC2.10 (GND), IC3.19 (G) and 14 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C16.2, C18.2, C20.2, IC1.2 (GND), IC2.19 (G), IC2.10 (GND), IC3.19 (G) and 14 more in the pin evidence |
| 18 | IM0 | R8.2, X2.6 (IM0) |
| 17 | IM1 | R9.2, X2.7 (IM1) |
| 16 | IM2 | R11.1, SJ3.2, X2.8 (IM2) |
| 7 | LCD_CS_5V | IC3.5 (A4), JP1.3 |
| 10 | LCD_LITE | D4.C, JP1.8 |
| 9 | LCD_RST_5V | IC3.9 (A8), IC4.2 (/RESET), JP1.7, R6.1 |
| 8 | LCD_RS_5V | IC3.6 (A5), JP1.4 |
| 4 | LCD_WR_5V | IC3.7 (A6), JP1.5 |
| 12 | LCD_X+ | JP1.9, X2.46 (XL) |
| 14 | LCD_X- | JP1.11, X2.44 (XR) |
| 11 | LCD_Y+ | JP1.10, X2.47 (YU) |
| 13 | LCD_Y- | JP1.12, X2.45 (YD) |
| 6 | SDI_5V | IC3.4 (A3) |
| 5 | SDO | X1.7 (DATA_OUT), X2.33 (SDO) |
| 19 | SD_CS_5V | IC3.3 (A2) |
| 3 | VCC | C1.1, C3.1, C4.1, IC1.5 (VOUT), IC2.20 (VCC), IC3.1 (DIR), IC3.20 (VCC), IC4.3 (VCC), R2.2, R6.2, R8.1, R9.1 and 5 more in the pin evidence |
