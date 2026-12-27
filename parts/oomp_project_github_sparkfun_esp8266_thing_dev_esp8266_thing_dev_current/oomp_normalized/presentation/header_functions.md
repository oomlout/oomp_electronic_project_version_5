# ESP8266 Thing Dev · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U4. The FTS31XS-U value conflicts with the FT231XS symbol on SSOP20 lands.

## JP5 · VIN input

VIN and ground share JP3, the 2 mm JST at JP4 and the 3.5 mm terminal at JP6.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-) and 27 more in the pin evidence |
| 2 | VIN | C5.1, D1.C, JP3.2, JP4.2, JP6.2, S1.3 (S), U1.1 (IN) |

## JP2 · Serial and reset

U0RXI reaches the bridge through R12. U0TXO, RESET, GPIO2 and GPIO14 also reach this row.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-) and 26 more in the pin evidence |
| 10 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-) and 26 more in the pin evidence |
| 3 | GPIO2 | R11.1, U2.14 (GPIO2) |
| 4 | GPIO14 | U2.9 (MTMS/SPICLK/GPIO14) |
| 5 | RESET | Q1.3 (C), R5.1, SJ2.2, U2.32 (EXT_RSTB) |
| 7 | U0RXI | R12.1, U2.25 (U0RXD) |
| 6 | U0TXO | R13.1, U2.26 (U0TXD) |
| 8 | USBVCC | C12.1, C13.A (+), D1.A, F1.2, R15.1, R16.1, U4.15 (VCC) |
| 2 | VCC | C1.1, C2.1, C6.1, C10.1, D2.A, D3.A, R2.2, R5.2, R11.2, R14.2, U1.5 (OUT), U2.1 (VDDA) and 7 more in the pin evidence |
| 9 | unconnected-(JP2-Pad9) | — |

## JP3 · Analog and I/O

ADC and GPIO0, 4, 5, 12, 13, 15 and 16 reach U2. Check boot and sleep links.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ADC | U2.6 (TOUT/ADC) |
| 1 | GND | C1.2, C2.2, C3.1, C4.1, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.C (-) and 27 more in the pin evidence |
| 4 | GPIO0 | Q2.3 (C), R14.1, U2.15 (SPICS2/GPIO0) |
| 5 | GPIO4 | U2.16 (GPIO4) |
| 3 | GPIO5 | R6.1, U2.24 (GPIO5) |
| 7 | GPIO12 | U2.10 (MTDI/SPIQ/GPIO12) |
| 6 | GPIO13 | U2.12 (MTCK/SPID/GPIO13) |
| 10 | GPIO15 | R17.2, U2.13 (MTDO/SPICS/GPIO15) |
| 8 | GPIO16 | SJ2.1, U2.8 (XPD_DCDC/GPIO16) |
| 2 | VIN | C5.1, D1.C, JP4.2, JP5.2, JP6.2, S1.3 (S), U1.1 (IN) |
