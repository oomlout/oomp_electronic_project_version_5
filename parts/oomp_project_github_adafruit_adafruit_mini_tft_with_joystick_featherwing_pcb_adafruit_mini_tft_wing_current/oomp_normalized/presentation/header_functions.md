# Adafruit Mini TFT Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · TFT and controls

SCK and MOSI go to the panel. Jumpers select CS and DC. SDA and SCL reach IC2 for controls.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | IC2.24 (VDD), R5.2, R6.2, R7.2, U$2.10 (VDDIO), U$2.11 (VDD), U$2.2 (LEDA) |
| 4 | GND | IC2.23 (GND), IC2.THERM (GND), SJ8.2, SJ9.2, SW1.A (P), SW1.A' (P1), SW2.B (S), SW2.B' (S1), SW3.B (S), SW3.B' (S1), SW4.4 (COM), U$2.1 (GND) and 2 more in the pin evidence |
| 12 | MOSI | U$2.8 (DATA) |
| 19 | N$4 | SJ1.1 |
| 20 | N$3 | SJ2.1 |
| 21 | N$5 | SJ3.1 |
| 22 | N$6 | SJ4.1 |
| 23 | N$7 | SJ5.1 |
| 24 | N$8 | SJ6.1 |
| 11 | SCK | U$2.9 (CLOCK) |
| 18 | SCL | IC2.16 (PA23/I2C/I7/SERCOM1.1), R6.1 |
| 17 | SDA | IC2.15 (PA22/I2C/I6/SERCOM1.0), R5.1 |
| 26 | — | — |
| 28 | — | — |
| 3 | unconnected-(MS1-AREF-Pad3) | — |
| 27 | unconnected-(MS1-EN-Pad27) | — |
| 25 | unconnected-(MS1-GPIO13-Pad25) | — |
| 5 | unconnected-(MS1-GPIOA0-Pad5) | — |
| 6 | unconnected-(MS1-GPIOA1-Pad6) | — |
| 7 | unconnected-(MS1-GPIOA2-Pad7) | — |
| 8 | unconnected-(MS1-GPIOA3-Pad8) | — |
| 9 | unconnected-(MS1-GPIOA4-Pad9) | — |
| 10 | unconnected-(MS1-GPIOA5-Pad10) | — |
| 13 | unconnected-(MS1-GPIOMISO-Pad13) | — |
| 14 | unconnected-(MS1-GPIORX-Pad14) | — |
| 15 | unconnected-(MS1-GPIOTX-Pad15) | — |
| 16 | unconnected-(MS1-NC-Pad16) | — |
| 1 | !RESET | IC2.18 (PA28/~{RESET}), SW1.B (S), SW1.B' (S1) |
