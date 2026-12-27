# Spark Fun Transmogri Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · SPI adapter

Only MISO, MOSI and SCK are assigned on the six lands.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | MISO | JP3.5, JP3.5@2 (5) |
| 4 | MOSI | JP3.4, JP3.4@2 (4) |
| 3 | SCK | JP3.6, JP3.6@2 (6) |
| 1 | unconnected-(J2-Pad1) | — |
| 2 | unconnected-(J2-Pad2) | — |
| 6 | unconnected-(J2-Pad6) | — |

## JP1 · Digital and I2C row

Positions 8 to 10, AREF, ground, SCL and SDA have peers. Positions 11 to 13 end here.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 8 | JP3.1, JP3.1@2 (1) |
| 2 | 9 | JP3.2, JP3.2@2 (2) |
| 3 | 10 | JP3.3, JP3.3@2 (3) |
| 4 | 11 | — |
| 5 | 12 | — |
| 6 | 13 | — |
| 8 | AREF | JP3.8, JP3.8@2 (8) |
| 7 | GND | JP3.7, JP3.7@2 (7), JP6.2, JP6.2-2 (2), JP6.3, JP6.3-2 (3), JP7.2, JP7.3 |
| 10 | SCL | JP9.6, JP9.6-2 (6) |
| 9 | SDA | JP9.5, JP9.5-2 (5) |

## JP2 · Digital I/O

Contacts 0–7 map across the host rows.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0 | JP8.1 |
| 1@2 | 0 | JP8.1 |
| 2 | 1 | JP8.2 |
| 2@2 | 1 | JP8.2 |
| 3 | 2 | JP8.3 |
| 3@2 | 2 | JP8.3 |
| 4 | 3 | JP8.4 |
| 4@2 | 3 | JP8.4 |
| 5 | 4 | JP8.5 |
| 5@2 | 4 | JP8.5 |
| 6 | 5 | JP8.6 |
| 6@2 | 5 | JP8.6 |
| 7 | 6 | JP8.7 |
| 7@2 | 6 | JP8.7 |
| 8 | 7 | JP8.8 |
| 8@2 | 7 | JP8.8 |

## JP3 · SPI and GPIO

MISO, MOSI and SCK share the row with pins 8–10.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 8 | JP1.1 |
| 1@2 | 8 | JP1.1 |
| 2 | 9 | JP1.2 |
| 2@2 | 9 | JP1.2 |
| 3 | 10 | JP1.3 |
| 3@2 | 10 | JP1.3 |
| 8 | AREF | JP1.8 |
| 8@2 | AREF | JP1.8 |
| 7 | GND | JP1.7, JP6.2, JP6.2-2 (2), JP6.3, JP6.3-2 (3), JP7.2, JP7.3 |
| 7@2 | GND | JP1.7, JP6.2, JP6.2-2 (2), JP6.3, JP6.3-2 (3), JP7.2, JP7.3 |
| 5 | MISO | J2.5 |
| 5@2 | MISO | J2.5 |
| 4 | MOSI | J2.4 |
| 4@2 | MOSI | J2.4 |
| 6 | SCK | J2.3 |
| 6@2 | SCK | J2.3 |

## JP6 · Power and control

VIN, 5V, 3.3V and reset span the rows.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | JP7.5 |
| 5-2 | 3.3V | JP7.5 |
| 4 | 5V | JP7.4 |
| 4-2 | 5V | JP7.4 |
| 2 | GND | JP1.7, JP3.7, JP3.7@2 (7), JP7.2, JP7.3 |
| 2-2 | GND | JP1.7, JP3.7, JP3.7@2 (7), JP7.2, JP7.3 |
| 3 | GND | JP1.7, JP3.7, JP3.7@2 (7), JP7.2, JP7.3 |
| 3-2 | GND | JP1.7, JP3.7, JP3.7@2 (7), JP7.2, JP7.3 |
| 6 | RESET | JP7.6 |
| 6-2 | RESET | JP7.6 |
| 1 | VIN | JP7.1 |
| 1-2 | VIN | JP7.1 |

## JP9 · Host I²C

SCL/SDA and A0–3 reach the host rows.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | JP4.P$6 (6) |
| 1-2 | A0 | JP4.P$6 (6) |
| 2 | A1 | JP4.P$5 (5) |
| 2-2 | A1 | JP4.P$5 (5) |
| 3 | A2 | JP4.P$4 (4) |
| 3-2 | A2 | JP4.P$4 (4) |
| 4 | A3 | JP4.P$3 (3) |
| 4-2 | A3 | JP4.P$3 (3) |
| 6 | SCL | JP1.10 |
| 6-2 | SCL | JP1.10 |
| 5 | SDA | JP1.9 |
| 5-2 | SDA | JP1.9 |

## JP4 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$6 | A0 | JP9.1, JP9.1-2 (1) |
| P$5 | A1 | JP9.2, JP9.2-2 (2) |
| P$4 | A2 | JP9.3, JP9.3-2 (3) |
| P$3 | A3 | JP9.4, JP9.4-2 (4) |
| P$2 | A4 | — |
| P$1 | A5 | — |

## JP7 · Power and control

VIN, 5V, 3.3V and reset span the rows.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | JP6.5, JP6.5-2 (5) |
| 4 | 5V | JP6.4, JP6.4-2 (4) |
| 2 | GND | JP1.7, JP3.7, JP3.7@2 (7), JP6.2, JP6.2-2 (2), JP6.3, JP6.3-2 (3) |
| 3 | GND | JP1.7, JP3.7, JP3.7@2 (7), JP6.2, JP6.2-2 (2), JP6.3, JP6.3-2 (3) |
| 7 | IOREF | — |
| 6 | RESET | JP6.6, JP6.6-2 (6) |
| 1 | VIN | JP6.1, JP6.1-2 (1) |
| 8 | unconnected-(JP7-Pad8) | — |

## JP8 · Digital I/O

Contacts 0–7 map across the host rows.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0 | JP2.1, JP2.1@2 (1) |
| 2 | 1 | JP2.2, JP2.2@2 (2) |
| 3 | 2 | JP2.3, JP2.3@2 (3) |
| 4 | 3 | JP2.4, JP2.4@2 (4) |
| 5 | 4 | JP2.5, JP2.5@2 (5) |
| 6 | 5 | JP2.6, JP2.6@2 (6) |
| 7 | 6 | JP2.7, JP2.7@2 (7) |
| 8 | 7 | JP2.8, JP2.8@2 (8) |
