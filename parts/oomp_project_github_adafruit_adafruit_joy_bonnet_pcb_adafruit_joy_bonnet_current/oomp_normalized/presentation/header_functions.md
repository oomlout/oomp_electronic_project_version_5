# Adafruit Joy Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI1 · Pi interface

SDA and SCL reach U1. Eight buttons ground host inputs. BCLK, LRCLK and DIN have no audio peer.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | — |
| 4 | +5V | — |
| 1 | 3.3V | JOY1.X+ (E), JOY1.Y+ (E), U1.8 (VDD) |
| 17 | 3.3V | JOY1.X+ (E), JOY1.Y+ (E), U1.8 (VDD) |
| 32 | A | SW5.B (S), SW5.B' (S1) |
| 31 | B | SW4.B (S), SW4.B' (S1) |
| 12 | BCLK | — |
| 40 | DIN | — |
| 28 | EECLK | — |
| 27 | EEDATA | — |
| 14 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 20 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 25 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 30 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 34 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 39 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 6 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 9 | GND | JOY1.X- (A), JOY1.Y- (A), SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P), SW4.A' (P1), SW5.A (P), SW5.A' (P1) and 7 more in the pin evidence |
| 7 | GPIO4 | — |
| 29 | GPIO5 | — |
| 11 | GPIO17 | — |
| 18 | GPIO24 | — |
| 22 | GPIO25 | — |
| 13 | GPIO27 | — |
| 35 | LRCLK | — |
| 15 | PLAYER1 | UNK2.B (S), UNK2.B' (S1) |
| 16 | PLAYER2 | UNK1.B (S), UNK1.B' (S1) |
| 10 | RXD | — |
| 5 | SCL | U1.10 (SCL) |
| 3 | SDA | U1.9 (SDA) |
| 38 | SELECT | SW8.B (S), SW8.B' (S1) |
| 24 | SPI_CE0 | — |
| 26 | SPI_CE1 | — |
| 21 | SPI_MISO | — |
| 19 | SPI_MOSI | — |
| 23 | SPI_SCLK | — |
| 37 | START | SW1.B (S), SW1.B' (S1) |
| 8 | TXD | — |
| 36 | X | SW3.B (S), SW3.B' (S1) |
| 33 | Y | SW2.B (S), SW2.B' (S1) |
