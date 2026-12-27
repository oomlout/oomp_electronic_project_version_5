# Adafruit 2.4in TFT Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Parallel TFT and touch

Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | VIN | C2.1, C5.1, IC1.1 (VIN), IC1.3 (EN), JP2.2, R7.2 |
| 3 | CS | IC3.5 (A4), JP2.7 |
| 13 | D0 | IC2.2 (A1) |
| 14 | D1 | IC2.3 (A2) |
| 15 | D2 | IC2.4 (A3) |
| 16 | D3 | IC2.5 (A4) |
| 17 | D4 | IC2.6 (A5) |
| 18 | D5 | IC2.7 (A6) |
| 19 | D6 | IC2.8 (A7) |
| 20 | D7 | IC2.9 (A8) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, IC1.2 (GND), IC2.19 (G), IC2.10 (GND), IC3.19 (G), IC3.10 (GND), IC4.1 (GND) and 14 more in the pin evidence |
| 8 | LITE | JP2.10, R5.1, R7.1 |
| 6 | RD | IC2.1 (DIR), IC3.8 (A7), R12.2 |
| 7 | RST | IC3.9 (A8), IC4.2 (/RESET), JP2.9, R6.1 |
| 4 | RS_CLK | IC3.6 (A5), JP2.4 |
| 5 | WR_DC | IC3.7 (A6), JP2.8 |
| 9 | X+ | JP2.12, U$10.46 (XL) |
| 11 | X- | JP2.14, U$10.44 (XR) |
| 10 | Y+ | JP2.11, U$10.47 (YU) |
| 12 | Y- | JP2.13, U$10.45 (YD) |

## JP2 · TFT, SD card and touch

LCD_RS clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | VIN | C2.1, C5.1, IC1.1 (VIN), IC1.3 (EN), JP1.2, R7.2 |
| 20 | CARDDET | X1.CD2 (CARD_DETECT1) |
| 7 | CS | IC3.5 (A4), JP1.3 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, IC1.2 (GND), IC2.19 (G), IC2.10 (GND), IC3.19 (G), IC3.10 (GND), IC4.1 (GND) and 14 more in the pin evidence |
| 15 | IM0 | R10.1, SJ1.1, U$10.6 (IM0) |
| 16 | IM1 | R11.1, SJ2.1, U$10.7 (IM1) |
| 17 | IM2 | R9.2, SJ3.2, U$10.8 (IM2) |
| 18 | IM3 | R8.2, SJ4.2, U$10.9 (IM3) |
| 10 | LITE | JP1.8, R5.1, R7.1 |
| 5 | MISO | U$10.33 (SDO), X1.7 (DATA_OUT) |
| 6 | MOSI | IC3.4 (A3) |
| 9 | RST | IC3.9 (A8), IC4.2 (/RESET), JP1.7, R6.1 |
| 4 | RS_CLK | IC3.6 (A5), JP1.4 |
| 19 | SD_CS | IC3.3 (A2) |
| 3 | +3V | C1.1, C3.1, C4.1, C6.1, IC1.5 (VOUT), IC2.20 (VCC), IC3.1 (DIR), IC3.20 (VCC), IC4.3 (VCC), R1.1, R2.1, R3.1 and 10 more in the pin evidence |
| 8 | WR_DC | IC3.7 (A6), JP1.5 |
| 12 | X+ | JP1.9, U$10.46 (XL) |
| 14 | X- | JP1.11, U$10.44 (XR) |
| 11 | Y+ | JP1.10, U$10.47 (YU) |
| 13 | Y- | JP1.12, U$10.45 (YD) |
