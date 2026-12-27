# INA219 Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather sensor bus

SCL and SDA carry sensor traffic alongside the 3.3 V rail and ground.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | A0.1, A1.1, C1.1, JP3.15, R6.5 (2), R6.6 (2), U1.4 (VCC) |
| 5 | A | JP3.12 |
| 3 | AREF | JP3.14 |
| 6 | B | JP3.11 |
| 7 | C | JP3.10 |
| 8 | D | JP3.9 |
| 9 | E | JP3.8 |
| 27 | EN | JP1.2 |
| 10 | F | JP3.7 |
| 16 | G | JP3.1 |
| 4 | GND | C1.2, JP3.13, R6.7 (2), R6.8 (2), SW1.B (S), SW1.B' (S1), U1.3 (GND) |
| 19 | H | JP1.10 |
| 20 | I | JP1.9 |
| 21 | J | JP1.8 |
| 22 | K | JP1.7 |
| 23 | L | JP1.6 |
| 24 | M | JP1.5 |
| 13 | MISO | JP3.4 |
| 12 | MOSI | JP3.5 |
| 25 | N | JP1.4 |
| 1 | RESET | JP3.16, SW1.A (P), SW1.A' (P1) |
| 14 | RX | JP3.3 |
| 11 | SCK | JP3.6 |
| 18 | SCL | JP1.11, R6.3 (1), U1.5 (SCL) |
| 17 | SDA | JP1.12, R6.4 (1), U1.6 (SDA) |
| 15 | TX | JP3.2 |
| 26 | USB | JP1.3 |
| 28 | VBAT | JP1.1 |

## JP1 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 10 | H | MS1.19 (GPIO5) |
| 9 | I | MS1.20 (GPIO6) |
| 8 | J | MS1.21 (GPIO9) |
| 7 | K | MS1.22 (GPIO10) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | MS1.18 (GPIOSCL), R6.3 (1), U1.5 (SCL) |
| 12 | SDA | MS1.17 (GPIOSDA), R6.4 (1), U1.6 (SDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | A0.1, A1.1, C1.1, MS1.2 (3V), R6.5 (2), R6.6 (2), U1.4 (VCC) |
| 12 | A | MS1.5 (GPIOA0) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, MS1.4 (GND), R6.7 (2), R6.8 (2), SW1.B (S), SW1.B' (S1), U1.3 (GND) |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 16 | RESET | MS1.1 (~{RESET}), SW1.A (P), SW1.A' (P1) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX) |

## JP2 · Current shunt

VIN+ and VIN− span R5 and reach the INA219 sense pins.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | VIN+ | J1.2, R5.2, U1.1 (VIN+) |
| 1 | VIN- | J1.1, R5.1, U1.2 (VIN-) |
