# FT232 R Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RXD, TXD · connects to U1 FT232R

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, JP1.5, S1.1 (O), U1.17 (3V3OUT) |
| 4 | GND | C1.2, C2.2, C5.C (-), JP1.1, JP2.7, JP7.GND1 (GND), U1.18 (GND18), U1.21 (GND21), U1.25 (AGND), U1.26 (TEST), U1.7 (GND7) |
| 3 | RXD | JP2.5, U1.5 (RXD) |
| 2 | TXD | JP2.1, U1.1 (TXD) |

## JP1 · USB serial control and LEDs

Access CTS, PWREN, SLEEP, TXDEN, RXLED and TXLED next to the supply rails.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, JP3.1, S1.1 (O), U1.17 (3V3OUT) |
| 6 | CTS | U1.11 (CTS) |
| 1 | GND | C1.2, C2.2, C5.C (-), JP2.7, JP3.4, JP7.GND1 (GND), U1.18 (GND18), U1.21 (GND21), U1.25 (AGND), U1.26 (TEST), U1.7 (GND7) |
| 9 | PWREN | U1.14 (PWREN) |
| 3 | RXLED | LED2.C, U1.22 (RXLED) |
| 7 | SLEEP | U1.12 (SLEEP) |
| 8 | TXDEN | U1.13 (TXDEN) |
| 2 | TXLED | LED1.C, U1.23 (TXLED) |
| 4 | VCC | C2.1, C5.A (+), F1.2, S1.3 (S), U1.20 (VCC) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes DCD, DSR, DTR, GND, RI, RTS, RXD and more · connects to U1 FT232R

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | DCD | U1.10 (DCD) |
| 8 | DSR | U1.9 (DSR) |
| 2 | DTR | U1.2 (DTR) |
| 7 | GND | C1.2, C2.2, C5.C (-), JP1.1, JP3.4, JP7.GND1 (GND), U1.18 (GND18), U1.21 (GND21), U1.25 (AGND), U1.26 (TEST), U1.7 (GND7) |
| 6 | RI | U1.6 (RI) |
| 3 | RTS | U1.3 (RTS) |
| 5 | RXD | JP3.3, U1.5 (RXD) |
| 1 | TXD | JP3.2, U1.1 (TXD) |
| 4 | VCCIO | R1.2, R2.2, S1.2 (P), U1.4 (VCCIO) |
