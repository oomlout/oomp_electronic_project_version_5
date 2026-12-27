# Spark Fun Si4707 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Antenna contact

J4 is labelled ANT and exposes GND and SJ2 pin 3. The selected antenna path depends on SJ2.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C5.1, C6.1, C10.2, C11.2, D1.2 (VP), D1.3 (VN), J3.7, JP3.2, L1.2, U1.12 (GND) and 7 more in the pin evidence |
| 2 | Net-(J4-Pad2) | SJ2.3 |

## JP3 · Stereo audio

LA and RA reach the LEFT and RIGHT pins on U2 alongside GND.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C5.1, C6.1, C10.2, C11.2, D1.2 (VP), D1.3 (VN), J3.7, J4.1, L1.2, U1.12 (GND) and 7 more in the pin evidence |
| 3 | LA | L3.2, U2.TIP (LEFT) |
| 1 | RA | L2.2, U2.RING (RIGHT) |

## J3 · Radio control and status

Access SCLK-O, SDIO-O, SEN-O and RST-O with GPO1 and GPO2. Check the selected serial mode.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, C2.1, C11.1, R5.2, R6.2, R7.2, R8.2, U1.10 (VIO), U1.11 (VDD), U3.8 (VDD) |
| 7 | GND | C1.2, C2.2, C5.1, C6.1, C10.2, C11.2, D1.2 (VP), D1.3 (VN), J4.1, JP3.2, L1.2, U1.12 (GND) and 7 more in the pin evidence |
| 2 | GPO1 | U1.19 (GPO1) |
| 1 | GPO2 | U1.18 (GPO2) |
| 3 | RST-O | R1.2 |
| 5 | SCLK-O | R3.2 |
| 6 | SDIO-O | R4.2 |
| 4 | SEN-O | R2.2 |
