# Adafruit 3.5 inch 480x320 Capacitive Touch Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check the SOT23 reset device. IC4 is marked APX803-SAG on an AXP083-SAG symbol.

## JP1 · Parallel TFT

LCD_DATA0 to 7 cross U1. RD also controls direction. Touch SCL and SDA cross Q2 and Q3. IRQ is direct.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.1, C5.1, C16.1, JP2.2, L1.P$1 (1), R3.1, R4.2, R13.2, R14.1, U3.5 (VIN), U4.1 (IN), U4.3 (EN) and 1 more in the pin evidence |
| 9 | CTP_IRQ | JP2.12, R5.1, X1.15 (INT), X2.46 (TP_IRQ) |
| 10 | CTP_SCL_5V | JP2.14, Q2.3 (D), R13.1, X1.13 (SCL) |
| 11 | CTP_SDA_5V | JP2.13, Q3.3 (D), R14.2, X1.14 (SDA) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C16.2, C18.2, C20.2, IC4.1 (GND), JP2.1 and 21 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C16.2, C18.2, C20.2, IC4.1 (GND), JP2.1 and 21 more in the pin evidence |
| 3 | LCD_CS_5V | JP2.7, R4.1, U2.5 (A4), X1.9 (DISP_CS) |
| 13 | LCD_DATA0_5V | U1.2 (A1) |
| 14 | LCD_DATA1_5V | U1.3 (A2) |
| 15 | LCD_DATA2_5V | U1.4 (A3) |
| 16 | LCD_DATA3_5V | U1.5 (A4) |
| 17 | LCD_DATA4_5V | U1.6 (A5) |
| 18 | LCD_DATA5_5V | U1.7 (A6) |
| 19 | LCD_DATA6_5V | U1.8 (A7) |
| 20 | LCD_DATA7_5V | U1.9 (A8) |
| 8 | LCD_LITE | D4.C, JP2.10, X1.2 (BACKLITE) |
| 6 | LCD_RD_5V | R12.2, U1.1 (T/R), U2.8 (A7) |
| 7 | LCD_RST_5V | IC4.2 (/RESET), JP2.9, R6.1, U2.9 (A8), X1.8 (RESET) |
| 4 | LCD_RS_5V | JP2.8, U2.6 (A5), X1.7 (DC) |
| 5 | LCD_WR_5V | JP2.4, U2.7 (A6), X1.4 (SCK) |

## JP2 · Serial TFT

LCD_WR provides the shared SD clock. SDI passes U2, SDO is direct. Separate chip selects and touch SCL, SDA and IRQ.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C2.1, C5.1, C16.1, JP1.2, L1.P$1 (1), R3.1, R4.2, R13.2, R14.1, U3.5 (VIN), U4.1 (IN), U4.3 (EN) and 1 more in the pin evidence |
| 20 | CARDDET | X1.17 (GPIO1), X3.CD1 (CARD_DETECT), X3.CD2 (CARD_DETECT) |
| 12 | CTP_IRQ | JP1.9, R5.1, X1.15 (INT), X2.46 (TP_IRQ) |
| 14 | CTP_SCL_5V | JP1.10, Q2.3 (D), R13.1, X1.13 (SCL) |
| 13 | CTP_SDA_5V | JP1.11, Q3.3 (D), R14.2, X1.14 (SDA) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C16.2, C18.2, C20.2, IC4.1 (GND), JP1.1 and 20 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C16.2, C18.2, C20.2, IC4.1 (GND), JP1.1 and 20 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C16.2, C18.2, C20.2, IC4.1 (GND), JP1.1 and 20 more in the pin evidence |
| 18 | IM0 | R8.2, X2.6 (IM0) |
| 17 | IM1 | R9.2, X2.7 (IM1) |
| 16 | IM2 | R11.1, SJ3.2, X2.8 (IM2) |
| 7 | LCD_CS_5V | JP1.3, R4.1, U2.5 (A4), X1.9 (DISP_CS) |
| 10 | LCD_LITE | D4.C, JP1.8, X1.2 (BACKLITE) |
| 9 | LCD_RST_5V | IC4.2 (/RESET), JP1.7, R6.1, U2.9 (A8), X1.8 (RESET) |
| 8 | LCD_RS_5V | JP1.4, U2.6 (A5), X1.7 (DC) |
| 4 | LCD_WR_5V | JP1.5, U2.7 (A6), X1.4 (SCK) |
| 6 | SDI_5V | U2.4 (A3), X1.5 (MOSI) |
| 5 | SDO | X1.6 (MISO), X2.33 (SDO), X3.7 (DATA_OUT) |
| 19 | SD_CS_5V | R3.2, U2.3 (A2), X1.10 (SD_CS) |
| 3 | VCC | C1.1, C3.1, C4.1, C6.1, C7.1, IC4.3 (VCC), Q2.1 (G), Q3.1 (G), R2.2, R5.2, R6.2, R8.1 and 12 more in the pin evidence |
