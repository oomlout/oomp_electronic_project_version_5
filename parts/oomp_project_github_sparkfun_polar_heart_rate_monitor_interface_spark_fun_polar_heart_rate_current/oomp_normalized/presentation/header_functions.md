# Spark Fun Polar Heart Rate · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · PIC serial interface

RX shares PIC TX and FT232 RXD. TX reaches PIC RX and can link to USB-TX through SJ1. Pins 1 and 2 carry 5V and GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C8.1, C14.1, F1.2, JP3.8, R1.1, R3.1, R5.1, R6.2, R7.2, U2.20 (VDD), U3.20 (VCC), U10.5 (VCC) |
| 2 | GND | C1.1, C2.1, C7.C (-), C8.2, C9.2, C11.2, C14.2, JP3.9, R9.1, SJ2.1, SJ3.1, SJ4.1 and 15 more in the pin evidence |
| 4 | RX | U2.17 (TX/RC6/SCL), U3.5 (RXD) |
| 3 | TX | SJ1.2, U2.18 (RX/RC7/SDA) |

## JP3 · PIC analog and digital access

AN0 through AN3 reach U2 RA0 through RA3. P0 and P1 reach RC0 and RC1. Pins 7 through 9 carry 3.3V, 5V and GND.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C7.A (+), C9.1, C11.1, R9.2, U1.1 (VCC), U1.2 (OSC_ON), U1.8 (WIDB_DET), U3.17 (3V3OUT), U3.4 (VCCIO) |
| 8 | 5V | C8.1, C14.1, F1.2, JP2.1, R1.1, R3.1, R5.1, R6.2, R7.2, U2.20 (VDD), U3.20 (VCC), U10.5 (VCC) |
| 1 | AN0 | U2.2 (RA0/AN0) |
| 2 | AN1 | U2.3 (RA1/AN1) |
| 3 | AN2 | U2.4 (RA2/AN2) |
| 4 | AN3 | U2.5 (RA3/AN3) |
| 9 | GND | C1.1, C2.1, C7.C (-), C8.2, C9.2, C11.2, C14.2, JP2.2, R9.1, SJ2.1, SJ3.1, SJ4.1 and 15 more in the pin evidence |
| 5 | P0 | U2.11 (RC0) |
| 6 | P1 | U2.12 (RC1) |

## U10 · PIC programming

PGC, PGD and VPP reach U2 and share the PGC and PGD lines with SJ8 and SJ9. Pins 4 and 5 carry GND and 5V. PGM is unassigned.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 5V | C8.1, C14.1, F1.2, JP2.1, JP3.8, R1.1, R3.1, R5.1, R6.2, R7.2, U2.20 (VDD), U3.20 (VCC) |
| 4 | GND | C1.1, C2.1, C7.C (-), C8.2, C9.2, C11.2, C14.2, JP2.2, JP3.9, R9.1, SJ2.1, SJ3.1 and 15 more in the pin evidence |
| 2 | PGC | SJ8.2, U2.27 (RB6/PGC) |
| 3 | PGD | SJ9.2, U2.28 (RB7/PGD) |
| 6 | VPP | R6.1, U2.1 (MCLR/VPP) |
| 1 | unconnected-(U10-PGM-Pad1) | — |
