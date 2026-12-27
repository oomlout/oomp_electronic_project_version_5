# Adafruit CP2105 Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, CTS1, DSR1, DTR1, RI1, RTS1, RX1 and more · connects to X1 CP2105

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C3.1, R7.2, X1.5 (VIO), X1.6 (VDD) |
| 3 | CTS1 | X1.10 (ECTS) |
| 2 | DSR1 | X1.14 (GPIO1_E/EDSR) |
| 7 | DTR1 | X1.15 (GPIO0_E/EDTR) |
| 8 | RI1 | X1.17 (ERI/~{SUSPEND}) |
| 4 | RTS1 | X1.11 (ERTS) |
| 5 | RX1 | JP1.2, X1.12 (ERXD) |
| 6 | TX1 | JP1.3, X1.13 (ETXD) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RX1, RX2, TX1, TX2, VBUS · connects to X1 CP2105

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP2.2, R3.1, R4.1, R5.1, X1.2 (GND), X1.THERM (GND), X2.A1B12 (GND) and 1 more in the pin evidence |
| 2 | RX1 | JP4.5, X1.12 (ERXD) |
| 4 | RX2 | JP2.6, X1.20 (RXD2) |
| 3 | TX1 | JP4.6, X1.13 (ETXD) |
| 5 | TX2 | JP2.5, X1.21 (TXD2) |
| 6 | VBUS | C2.1, C4.1, JP2.1, R6.2, X1.7 (REGIN), X2.A4B9 (VBUS), X2.B4A9 (VBUS) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes CTS2, DTR2, GND, RI2, RTS2, RX2, TX2 and more · connects to X1 CP2105

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | CTS2 | X1.18 (CTS2) |
| 4 | DTR2 | X1.23 (GPIO1_S/DTR2) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.1, R3.1, R4.1, R5.1, X1.2 (GND), X1.THERM (GND), X2.A1B12 (GND) and 1 more in the pin evidence |
| 3 | RI2 | X1.1 (RI2/~{SUSPEND}) |
| 7 | RTS2 | X1.19 (RTS2) |
| 6 | RX2 | JP1.4, X1.20 (RXD2) |
| 5 | TX2 | JP1.5, X1.21 (TXD2) |
| 1 | VBUS | C2.1, C4.1, JP1.6, R6.2, X1.7 (REGIN), X2.A4B9 (VBUS), X2.B4A9 (VBUS) |
