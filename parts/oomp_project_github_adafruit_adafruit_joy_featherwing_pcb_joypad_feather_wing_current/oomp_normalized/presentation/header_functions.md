# Joypad Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather joystick interface

PA22_SDA and PA23_SCL share the rows with reset, supply and ground.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | IC1.24 (VDD), JOY1.X+ (E), JOY1.Y+ (E), R3.2, R4.2, R5.2 |
| 4 | GND | D1.C, DOWN0.A (P), DOWN0.A' (P1), IC1.23 (GND), IC1.THERM (GND), JOY1.X- (A), JOY1.Y- (A), LEFT0.A (P), LEFT0.A' (P1), RIGHT0.A (P), RIGHT0.A' (P1), SJ8.2 and 7 more in the pin evidence |
| 19 | N$1 | SJ1.1 |
| 20 | N$2 | SJ2.1 |
| 21 | N$3 | SJ3.1 |
| 22 | N$4 | SJ4.1 |
| 23 | N$6 | SJ5.1 |
| 24 | N$7 | SJ6.1 |
| 25 | N$8 | SJ7.1 |
| 17 | PA22_SDA | IC1.15 (PA22/I2C/I6/SERCOM1.0), R3.1 |
| 18 | PA23_SCL | IC1.16 (PA23/I2C/I7/SERCOM1.1), R4.1 |
| 26 | — | — |
| 28 | — | — |
| 3 | unconnected-(MS1-AREF-Pad3) | — |
| 27 | unconnected-(MS1-EN-Pad27) | — |
| 5 | unconnected-(MS1-GPIOA0-Pad5) | — |
| 6 | unconnected-(MS1-GPIOA1-Pad6) | — |
| 7 | unconnected-(MS1-GPIOA2-Pad7) | — |
| 8 | unconnected-(MS1-GPIOA3-Pad8) | — |
| 9 | unconnected-(MS1-GPIOA4-Pad9) | — |
| 10 | unconnected-(MS1-GPIOA5-Pad10) | — |
| 13 | unconnected-(MS1-GPIOMISO-Pad13) | — |
| 12 | unconnected-(MS1-GPIOMOSI-Pad12) | — |
| 14 | unconnected-(MS1-GPIORX-Pad14) | — |
| 11 | unconnected-(MS1-GPIOSCK-Pad11) | — |
| 15 | unconnected-(MS1-GPIOTX-Pad15) | — |
| 16 | unconnected-(MS1-NC-Pad16) | — |
| 1 | !RESET | IC1.18 (PA28/~{RESET}), SW7.B (S), SW7.B' (S1) |
