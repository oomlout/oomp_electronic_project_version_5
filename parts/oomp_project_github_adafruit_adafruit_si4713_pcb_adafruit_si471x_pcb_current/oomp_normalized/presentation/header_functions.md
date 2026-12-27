# Adafruit Si471x PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, CS_5.0V, GND, GPO1, GPO2, LIN and more · connects to X3 3.5mm stereo / U1 Si471x

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +3V3 | C1.1, C4.1, Q1.1 (G), Q2.1 (G), R1.2, R4.1, R5.1, R6.1, U1.10 (VIO), U1.11 (VDD), U2.5 (OUT) |
| 3 | +5V | C5.1, R2.2, R3.1, U2.1 (IN), U2.3 (EN) |
| 10 | CS_5.0V | D1.C |
| 4 | GND | C1.2, C4.2, C5.2, C6.1, C7.1, L1.2, U1.12 (GND), U1.13 (DIN), U1.14 (DFS), U1.3 (RFGND), U1.THERM (GND), U2.2 (GND) and 1 more in the pin evidence |
| 7 | GPO1 | U1.19 (GPO1) |
| 6 | GPO2 | U1.18 (GPO2) |
| 2 | LIN | C2.1, X3.2 (P$5), X3.4 (P$4) |
| 1 | RIN | C3.1, X3.3 (P$2), X3.5 (P$3) |
| 11 | RST_5.0V | D2.C |
| 9 | SCL_5.0V | Q1.3 (D), R2.1 |
| 8 | SDA_5.0V | Q2.3 (D), R3.2 |

## ANT0 · FM transmitter antenna

Single contact at Si471x TXO and L1 on the transmitter output.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U1-TXO) | L1.1, U1.4 (TXO) |
