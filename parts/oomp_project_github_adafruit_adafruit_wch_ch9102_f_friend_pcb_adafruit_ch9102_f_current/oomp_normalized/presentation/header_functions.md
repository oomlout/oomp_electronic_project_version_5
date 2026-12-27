# Adafruit CH9102 F · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** IC1 value CH9102F conflicts with CP2102N-24 symbol and CP2014VREG label.

## JP4 · Digital I/O

Connect external digital inputs or outputs · Exposes #SUSP, 3.3V, GND, GPIO2, GPIO3, RST, SUSP and more · connects to IC1 CH9102F

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | #SUSP | IC1.15 (#SUSPEND) |
| 2 | 3.3V | C1.1, C3.1, IC1.6 (VDD), R1.2, R2.2, SJ1.1 |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC1.2 (GND), IC1.THERM (GND), JP1.1, R3.1, R4.1, R5.1, X2.A1B12 (GND) and 1 more in the pin evidence |
| 6 | GPIO2 | IC1.12 (GPIO2) |
| 5 | GPIO3 | IC1.11 (GPIO3) |
| 4 | RST | IC1.9 (#RST) |
| 8 | SUSP | IC1.17 (SUSPEND) |
| 1 | VBUS | C2.1, C4.1, IC1.7 (REGIN), JP1.3, R6.2, SJ1.3, X2.A4B9 (VBUS), X2.B4A9 (VBUS) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes CTS, GND, RTS, RXD, TXD, VBUS · connects to IC1 CH9102F

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | IC1.18 (CTS), JP2.1 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC1.2 (GND), IC1.THERM (GND), JP4.3, R3.1, R4.1, R5.1, X2.A1B12 (GND) and 1 more in the pin evidence |
| 6 | RTS | IC1.19 (RTS), JP2.2 |
| 5 | RXD | IC1.20 (RXD), JP2.3 |
| 4 | TXD | IC1.21 (TXD), JP2.4 |
| 3 | VBUS | C2.1, C4.1, IC1.7 (REGIN), JP4.1, R6.2, SJ1.3, X2.A4B9 (VBUS), X2.B4A9 (VBUS) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes CTS, DCD, DSR, DTR, RI, RTS, RXD and more · connects to IC1 CH9102F

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CTS | IC1.18 (CTS), JP1.2 |
| 7 | DCD | IC1.24 (DCD) |
| 5 | DSR | IC1.22 (DSR) |
| 6 | DTR | IC1.23 (DTR) |
| 8 | RI | IC1.1 (RI) |
| 2 | RTS | IC1.19 (RTS), JP1.6 |
| 3 | RXD | IC1.20 (RXD), JP1.5 |
| 4 | TXD | IC1.21 (TXD), JP1.4 |
