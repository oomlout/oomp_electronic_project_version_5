# Adafruit MPR121 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Electrodes

ELEC0 to ELEC11 reach the sensor directly. The remaining contact is ground.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | ELEC0 | U1.8 (ELE0) |
| 11 | ELEC1 | U1.9 (ELE1) |
| 10 | ELEC2 | U1.10 (ELE2) |
| 9 | ELEC3 | U1.11 (ELE3) |
| 8 | ELEC4 | U1.12 (ELE4/LED0) |
| 7 | ELEC5 | U1.13 (ELE5/LED1) |
| 6 | ELEC6 | U1.14 (ELE6/LED2) |
| 5 | ELEC7 | U1.15 (ELE7/LED3) |
| 4 | ELEC8 | U1.16 (ELE8/LED4) |
| 3 | ELEC9 | U1.17 (ELE9/LED5) |
| 2 | ELEC10 | U1.18 (ELE10/LED6) |
| 1 | ELEC11 | U1.19 (ELE11/LED7) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, JP2.3, R5.1, R6.1, U1.6 (VSS), U4.2 (GND) |

## JP2 · Touch control

SCL and SDA cross level translation. ADDR and IRQ reach U1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, Q1.1 (G), Q2.1 (G), R1.2, R3.2, R7.2, U1.20 (VDD), U4.5 (OUT) |
| 4 | ADDR | R6.2, U1.4 (ADDR) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, JP1.13, R5.1, R6.1, U1.6 (VSS), U4.2 (GND) |
| 7 | IRQ | D1.C, U1.1 (#IRQ) |
| 6 | SCL_5V | Q2.3 (D), R4.1 |
| 5 | SDA_5V | Q1.3 (D), R2.1 |
| 1 | VIN | C1.1, R2.2, R4.2, U4.1 (IN), U4.3 (EN) |
