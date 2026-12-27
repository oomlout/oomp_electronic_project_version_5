# Adafruit MPR121 Q QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Touch control

SCL and SDA cross level translation. ADDR and INT reach U1.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C6.1, C7.1, Q3.2 (G), Q3.5 (G), R1.2, R7.2, R8.2 (1), R8.4 (1), R9.1, SJ1.1, U1.20 (VDD), U2.5 (OUT) |
| 7 | ADDR | R6.2, SJ1.2, U1.4 (ADDR) |
| 3 | GND | C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C, JP1.13 and 4 more in the pin evidence |
| 6 | INT | D1.C, R1.1, U1.1 (#IRQ) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.6 (D), R8.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.3 (D), R8.6 (2) |
| 1 | VCC | C5.1, CONN3.2 (V+), CONN4.2 (V+), R8.1, R8.3 (1), U2.1 (IN), U2.3 (EN) |

## JP1 · Electrodes

ELEC0 to ELEC11 reach the sensor directly. The remaining contact is ground.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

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
| 13 | GND | C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C, JP2.3 and 4 more in the pin evidence |
