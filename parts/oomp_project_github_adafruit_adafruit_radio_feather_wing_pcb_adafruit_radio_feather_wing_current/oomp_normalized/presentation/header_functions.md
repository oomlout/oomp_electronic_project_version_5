# Adafruit Radio Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather radio interface

MISO, MOSI and SCK serve the radio. Verify the fitted module and select links.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, JP1.8, R1.2, R2.2, U4.5P (VDD) |
| 23 | A | JP7.1 |
| 22 | B | JP7.2 |
| 21 | C | JP7.3 |
| 20 | D | JP7.4 |
| 19 | E | JP7.5 |
| 27 | EN | JP2.2 |
| 10 | F | JP4.1 |
| 24 | G | JP2.5 |
| 4 | GND | C1.2, JP1.6, SW1.A (P), SW1.A' (P1), U4.16P (GND), U4.2P (GND), U4.9P (GND), X1.GND@1 (GND1), X1.GND@2 (GND2), X1.GND@3 (GND3), X1.GND@4 (GND4) |
| 25 | H | JP2.4 |
| 5 | I | JP1.5 |
| 6 | J | JP1.4 |
| 7 | K | JP1.3 |
| 8 | L | JP1.2 |
| 9 | M | JP1.1 |
| 13 | MISO | U4.10P (MISO) |
| 12 | MOSI | U4.11P (MOSI) |
| 16 | NC | — |
| 3 | Net-(MS1-AREF) | JP1.7 |
| 1 | Net-(MS1-~{RESET}) | JP1.9, SW1.B (S), SW1.B' (S1) |
| 14 | RX | JP4.2 |
| 11 | SCK | U4.12P (SCK) |
| 18 | SCL | JP6.1 |
| 17 | SDA | JP6.2 |
| 15 | TX | JP4.3 |
| 26 | USB | JP2.3 |
| 28 | VBAT | JP2.1 |

## JP6 · I²C access

SCL and SDA pass through from MS1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCL | MS1.18 (GPIOSCL) |
| 2 | SDA | MS1.17 (GPIOSDA) |

## JP4 · Serial access

RX and TX share this row with F.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | F | MS1.10 (GPIOA5) |
| 2 | RX | MS1.14 (GPIORX) |
| 3 | TX | MS1.15 (GPIOTX) |

## JP5 · Control contacts

CS, IRQ and RST reach U4.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CS | R1.1, U4.13P (NSS) |
| 1 | IRQ | U4.6P (DIO0) |
| 3 | RST | R2.1, U4.14P (RESET) |

## JP2 · Power and control

VBAT, USB, EN and GPIO reach MS1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 5 | G | MS1.24 (GPIO12) |
| 4 | H | MS1.25 (GPIO13) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP3 · Digital I/O

DIO1 through DIO5 reach U4.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIO1 | U4.7P (DIO1) |
| 2 | DIO2 | U4.8P (DIO2) |
| 3 | DIO3 | U4.3P (DIO3) |
| 4 | DIO4 | U4.4P (DIO4) |
| 5 | DIO5 | U4.15P (DIO5) |

## JP7 · Host breakout

Host contacts pass through from MS1. See each pin for its GPIO assignment.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A | MS1.23 (GPIO11) |
| 2 | B | MS1.22 (GPIO10) |
| 3 | C | MS1.21 (GPIO9) |
| 4 | D | MS1.20 (GPIO6) |
| 5 | E | MS1.19 (GPIO5) |

## JP1 · Host breakout

Host contacts pass through from MS1. See each pin for its GPIO assignment.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, MS1.2 (3V), R1.2, R2.2, U4.5P (VDD) |
| 6 | GND | C1.2, MS1.4 (GND), SW1.A (P), SW1.A' (P1), U4.16P (GND), U4.2P (GND), U4.9P (GND), X1.GND@1 (GND1), X1.GND@2 (GND2), X1.GND@3 (GND3), X1.GND@4 (GND4) |
| 5 | I | MS1.5 (GPIOA0) |
| 4 | J | MS1.6 (GPIOA1) |
| 3 | K | MS1.7 (GPIOA2) |
| 2 | L | MS1.8 (GPIOA3) |
| 1 | M | MS1.9 (GPIOA4) |
| 7 | Net-(MS1-AREF) | MS1.3 (AREF) |
| 9 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
