# Adafruit CP2104 Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Digital I/O

Connect external digital inputs or outputs · Exposes #SUSP, 3.3V, GND, GPIO2, GPIO3, RST, SUSP and more · connects to U1 CP2104

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | #SUSP | U1.15 (#SUSPEND) |
| 2 | 3.3V | C3.1, R1.2, R2.2, U1.5 (VIO), U1.6 (VDD) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, JP1.1, U1.2 (GND), U1.THERM (TP), X1.BASE@1 (GND), X1.BASE@2 (GND), X1.GND, X1.SPRT@1 (GND), X1.SPRT@2 (GND) and 2 more in the pin evidence |
| 6 | GPIO2 | U1.12 (GPIO2) |
| 5 | GPIO3 | U1.11 (GPIO3) |
| 4 | RST | U1.9 (#RST) |
| 8 | SUSP | U1.17 (SUSPEND) |
| 1 | VBUS | C2.1, C4.1, JP1.3, U1.7 (REGIN), U1.8 (VBUS), X1.VBUS |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes CTS, GND, RTS, RXD, TXD, VBUS · connects to U1 CP2104

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | JP2.1, U1.18 (CTS) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, JP4.3, U1.2 (GND), U1.THERM (TP), X1.BASE@1 (GND), X1.BASE@2 (GND), X1.GND, X1.SPRT@1 (GND), X1.SPRT@2 (GND) and 2 more in the pin evidence |
| 6 | RTS | JP2.2, U1.19 (RTS) |
| 5 | RXD | JP2.3, U1.20 (RXD) |
| 4 | TXD | JP2.4, U1.21 (TXD) |
| 3 | VBUS | C2.1, C4.1, JP4.1, U1.7 (REGIN), U1.8 (VBUS), X1.VBUS |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes CTS, DCD, DSR, DTR, RI, RTS, RXD and more · connects to U1 CP2104

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CTS | JP1.2, U1.18 (CTS) |
| 7 | DCD | U1.24 (DCD) |
| 5 | DSR | U1.22 (DSR) |
| 6 | DTR | U1.23 (DTR) |
| 8 | RI | U1.1 (RI) |
| 2 | RTS | JP1.6, U1.19 (RTS) |
| 3 | RXD | JP1.5, U1.20 (RXD) |
| 4 | TXD | JP1.4, U1.21 (TXD) |
