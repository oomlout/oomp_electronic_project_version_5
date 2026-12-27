# Spark Fun USB RS485 Converter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · RS-485 bus

Exposes A, B, GND · connects to JP2 M03SCREW / JP4 RJ45-8PTH

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A | JP2.2, JP4.8, R4.1, U2.6 (A) |
| 3 | B | JP2.3, JP4.7, R4.2, U2.7 (B) |
| 1 | GND | C1.2, C2.2, C3.2, C5.C (-), JP2.1, JP4.4, JP4.5, JP5.4, LED3.C, U1.18 (GND18), U1.21 (GND21), U1.25 (AGND) and 4 more in the pin evidence |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RX-I, TX-O · connects to U1 FT232R / U2 RS485

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, U1.17 (3V3OUT) |
| 4 | GND | C1.2, C2.2, C3.2, C5.C (-), JP2.1, JP3.1, JP4.4, JP4.5, LED3.C, U1.18 (GND18), U1.21 (GND21), U1.25 (AGND) and 4 more in the pin evidence |
| 3 | RX-I | U1.5 (RXD), U2.1 (RO) |
| 2 | TX-O | U1.1 (TXD), U2.4 (DI) |

## JP12 · Spare RJ45 contacts

These four pins reach JP4 pins 1, 2, 3 and 6. The RS-485 A and B lines are on JP3.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP12-Pad1) | JP4.1 |
| 2 | Net-(JP12-Pad2) | JP4.2 |
| 3 | Net-(JP12-Pad3) | JP4.3 |
| 4 | Net-(JP12-Pad4) | JP4.6 |
