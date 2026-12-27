# Adafruit EYESPI Breakout Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes BUSY, CARDCS, GPIO1, GPIO2, INT, MEM_CS, SCL and more · connects to X1 EYE_SPI_DISPLAY_FLIP

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | BUSY | X1.16 (BUSY/TE) |
| 1 | CARDCS | X1.10 (SD_CS) |
| 8 | GPIO1 | X1.17 (GPIO1) |
| 9 | GPIO2 | X1.18 (GPIO2) |
| 6 | INT | X1.15 (INT) |
| 2 | MEM_CS | X1.11 (MEM_CS) |
| 4 | SCL | X1.13 (SCL) |
| 5 | SDA | X1.14 (SDA) |
| 3 | TSCS | X1.12 (TS_CS) |

## JP2 · Display SPI and control

MISO, MOSI and SCK carry display data alongside TFTCS, TFTDC, TFTRST and LITE.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | X1.3 (GND), X1.SUPPORT1 (GND), X1.SUPPORT2 (GND) |
| 2 | LITE | X1.2 (BACKLITE) |
| 6 | MISO | X1.6 (MISO) |
| 5 | MOSI | X1.5 (MOSI) |
| 4 | SCK | X1.4 (SCK) |
| 9 | TFTCS | X1.9 (DISP_CS) |
| 7 | TFTDC | X1.7 (DC) |
| 8 | TFTRST | X1.8 (RESET) |
| 1 | VIN | X1.1 (VCC) |
