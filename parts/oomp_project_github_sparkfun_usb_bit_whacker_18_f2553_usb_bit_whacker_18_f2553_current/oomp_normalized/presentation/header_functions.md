# USB Bit Whacker 18 F2553 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify PIC18F2553 project identity against the PIC18F2455 value and symbol at U2.

## JP4 · PIC port A and VPP

RA0 through RA5 reach the microcontroller. VPP, VCC and ground are also present.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.2, JP2.10, JP3.3 (GND), LED1.C, LED2.C, LED3.C, S1.3, S2.3 and 3 more in the pin evidence |
| 8 | RA0 | U2.2 (RA0/AN0) |
| 7 | RA1 | U2.3 (RA1/AN1) |
| 6 | RA2 | U2.4 (RA2/AN2) |
| 5 | RA3 | U2.5 (RA3/AN3) |
| 4 | RA4 | U2.6 (RA4/AN4) |
| 3 | RA5 | U2.7 (RA5/AN4) |
| 2 | VCC | C2.1, C3.A (+), JP2.9, JP3.2 (VCC), R1.2, R4.2, R5.2, U2.20 (VDD), X1.VBUS |
| 9 | VPP | JP3.1 (VPP), R5.1, S1.1, U2.1 (MCLR/VPP) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes GND, PGC, PGD, RB0, RB1, RB2, RB3 and more · connects to U2 PIC18F2455 / JP3 PIC-ICSP-MINI

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.2, JP3.3 (GND), JP4.1, LED1.C, LED2.C, LED3.C, S1.3, S2.3 and 3 more in the pin evidence |
| 2 | PGC | JP3.5 (PGC), U2.27 (RB6/PGC) |
| 1 | PGD | JP3.4 (PGD), U2.28 (RB7/PGD) |
| 8 | RB0 | U2.21 (RB0/INT0) |
| 7 | RB1 | U2.22 (RB1/INT1/AN10) |
| 6 | RB2 | U2.23 (RB2/INT2/AN8) |
| 5 | RB3 | U2.24 (RB3/AN9) |
| 4 | RB4 | U2.25 (RB4/AN11) |
| 3 | RB5 | U2.26 (RB5/PGM) |
| 11 | RX | U2.18 (RX/RC7) |
| 12 | TX | U2.17 (TX/RC6) |
| 9 | VCC | C2.1, C3.A (+), JP3.2 (VCC), JP4.2, R1.2, R4.2, R5.2, U2.20 (VDD), X1.VBUS |
