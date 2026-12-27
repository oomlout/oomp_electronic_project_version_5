# AS726x Spectral · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check C1. Its 10uF value and 3.3V bypass placement conflict with the resistor symbol.

## EXT_LED0 · External illumination

The LED and 3.3V contacts provide access to the illumination circuit. Check the jumper setting.

[Highlight B3](functional_blocks.html#B3) · Physical role `illumination/led`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C4.1, C5.1, D1.A, D2.A, JP2.2, Q3.2 (G), Q3.5 (G), R2.1, R7.2, R8.6 (2) and 7 more in the pin evidence |
| 2 | LED | FTDI1.7, LED0.2, U2.15 (LED_DRV) |

## FTDI1 · I²C access + UART serial

Exposes GND, LED, RX/SCL, TX/SDA, VIN · connects to Q3 BSS138 / R8 10k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP2.3, U1.4 (VSS), U2.16 (GND), U3.2 (GND), UART0.2 |
| 7 | LED | EXT_LED0.2, LED0.2, U2.15 (LED_DRV) |
| 4 | RX/SCL | JP2.4, Q3.3 (D), R8.1 |
| 5 | TX/SDA | JP2.5, Q3.6 (D), R8.4 (1) |
| 3 | VIN | C3.1, JP2.1, R8.5 (2), R8.8 (2), U3.1 (IN), U3.3 (EN) |
| 2 | unconnected-(FTDI1-Pad2) | — |
| 6 | unconnected-(FTDI1-Pad6) | — |

## JP2 · I²C access + UART serial

Exposes 3.3V, GND, INT, RESET, RX/SCL, TX/SDA, VIN · connects to Q3 BSS138 / R8 10k

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C4.1, C5.1, D1.A, D2.A, EXT_LED0.1, Q3.2 (G), Q3.5 (G), R2.1, R7.2, R8.6 (2) and 7 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, FTDI1.1, U1.4 (VSS), U2.16 (GND), U3.2 (GND), UART0.2 |
| 7 | INT | U2.13 (INT) |
| 6 | RESET | D3.C |
| 4 | RX/SCL | FTDI1.4, Q3.3 (D), R8.1 |
| 5 | TX/SDA | FTDI1.5, Q3.6 (D), R8.4 (1) |
| 1 | VIN | C3.1, FTDI1.3, R8.5 (2), R8.8 (2), U3.1 (IN), U3.3 (EN) |
