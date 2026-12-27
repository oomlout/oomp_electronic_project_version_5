# Adafruit 2.13in e Ink Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI2 · Pi e-paper interface

MOSI and SCLK reach the display with CS, DC, RESET and BUSY. No MISO is assigned.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, C15.2, C21.1, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R5.2, R6.2 |
| 17 | 3.3V | C1.2, C15.2, C21.1, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R5.2, R6.2 |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| 11 | BUSY | EINK1.9 (BUSY) |
| 24 | CS | EINK1.12 (CS#), R5.1 |
| 15 | DC | EINK1.11 (D/C#) |
| 14 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 20 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 25 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 30 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 34 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 39 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 6 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 9 | GND | C1.1, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, CONN2.1 (GND) and 6 more in the pin evidence |
| 29 | GPIO5 | R2.1, SW4.P$2 |
| 31 | GPIO6 | R3.1, SW3.P$2 |
| 19 | MOSI | EINK1.14 (SDIO) |
| 13 | RESET | EINK1.10 (RES#), R6.1 |
| 23 | SCLK | EINK1.13 (SCK) |
| 5 | SCL_3V | CONN2.4 (SCL) |
| 3 | SDA_3V | CONN2.3 (SDA) |
| 26 | unconnected-(RPI2-#SPI_CE1-Pad26) | — |
| 28 | unconnected-(RPI2-EECLK-Pad28) | — |
| 27 | unconnected-(RPI2-EEDATA-Pad27) | — |
| 7 | unconnected-(RPI2-GPIO4-Pad7) | — |
| 32 | unconnected-(RPI2-GPIO12-Pad32) | — |
| 33 | unconnected-(RPI2-GPIO13-Pad33) | — |
| 36 | unconnected-(RPI2-GPIO16-Pad36) | — |
| 12 | unconnected-(RPI2-GPIO18-Pad12) | — |
| 35 | unconnected-(RPI2-GPIO19-Pad35) | — |
| 38 | unconnected-(RPI2-GPIO20-Pad38) | — |
| 40 | unconnected-(RPI2-GPIO21-Pad40) | — |
| 16 | unconnected-(RPI2-GPIO23-Pad16) | — |
| 18 | unconnected-(RPI2-GPIO24-Pad18) | — |
| 22 | unconnected-(RPI2-GPIO25-Pad22) | — |
| 37 | unconnected-(RPI2-GPIO26-Pad37) | — |
| 10 | unconnected-(RPI2-RXD-Pad10) | — |
| 21 | unconnected-(RPI2-SPI_MISO-Pad21) | — |
| 8 | unconnected-(RPI2-TXD-Pad8) | — |
