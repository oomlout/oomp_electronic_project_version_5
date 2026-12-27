# Adafruit FXOS8700 FXAS21002 9 Do F Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Motion interrupts

AINT1 and AINT2 expose the accelerometer interrupts. GINT1 and GINT2 expose the gyroscope interrupts.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AINT1 | U2.11 (INT1) |
| 4 | AINT2 | U2.9 (INT2) |
| 1 | GINT1 | U4.3 (INT1) |
| 2 | GINT2 | U4.2 (INT2) |

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, RST, SCL, SDA, VIN · connects to Q2 BSS138 / R4 10K

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C3.1, C4.1, C6.1, Q1.1 (G), Q2.1 (G), R1.2, R2.2, R5.1, R6.2, U1.5 (OUT), U2.1 (VDDIO), U2.10 (SA1/CS) and 6 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, Q3.2 (S), U1.2 (GND), U2.12 (GND), U2.13 (RESERVED), U2.3 (RESERVED) and 15 more in the pin evidence |
| 1 | RST | D1.C |
| 3 | SCL | Q2.3 (D), R4.1 |
| 2 | SDA | Q1.3 (D), R3.1 |
| 6 | VIN | C1.1, R3.2, R4.2, U1.1 (IN), U1.3 (EN) |
