# Qwiic Shield for Raspberry Pi · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J12 · I²C access

SCL and SDA reach the Pi.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | J1.4, J6.4, J7.4, J8.4, U3.5 (SCL/D3) |
| 1 | SDA | J1.3, J6.3, J7.3, J8.3, U3.3 (SDA/D2) |

## J2 · Serial access

RX and TX reach the Pi.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RX | U3.10 (RX/D15) |
| 1 | TX | U3.8 (TX/D14) |

## J3 · SPI and control

CS, MISO, MOSI and SCK reach the Pi.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS | U3.24 (CS/D8) |
| 2 | MISO | U3.21 (MISO/D9) |
| 1 | MOSI | U3.19 (MOSI/D10) |
| 3 | SCK | U3.23 (SCK/D11) |

## J5 · Power rails

Shared contacts on 3.3V, 5V, GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, J1.2, J6.2, J7.2, J8.2, U2.5 (OUT) |
| 1 | 5V | C1.1, U2.1 (IN), U2.3 (EN), U3.2 (5V), U3.4 (5V) |
| 3 | GND | C1.2, C3.2, J1.1, J6.1, J7.1, J8.1, U2.2 (GND), U3.14 (GND), U3.20 (GND), U3.25 (GND), U3.30 (GND), U3.34 (GND) and 3 more in the pin evidence |
| 4 | GND | C1.2, C3.2, J1.1, J6.1, J7.1, J8.1, U2.2 (GND), U3.14 (GND), U3.20 (GND), U3.25 (GND), U3.30 (GND), U3.34 (GND) and 3 more in the pin evidence |

## J4 · Digital I/O

D6, D7, D12, D16, D20 and D21 reach U3.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D6 | U3.31 (D6) |
| 1 | D7 | U3.26 (D7) |
| 2 | D12 | U3.32 (D12) |
| 4 | D16 | U3.36 (D16) |
| 5 | D20 | U3.38 (D20) |
| 6 | D21 | U3.40 (D21) |

## U3 · Pi peripheral I/O

SCL, SDA, SPI, RX, TX and GPIO reach the shield. ID_SCL and ID_SDA have no peers.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C1.1, J5.1, U2.1 (IN), U2.3 (EN) |
| 4 | 5V | C1.1, J5.1, U2.1 (IN), U2.3 (EN) |
| 24 | CS | J3.4 |
| 7 | D4 | — |
| 29 | D5 | — |
| 31 | D6 | J4.3 |
| 26 | D7 | J4.1 |
| 32 | D12 | J4.2 |
| 33 | D13 | — |
| 36 | D16 | J4.4 |
| 11 | D17 | — |
| 12 | D18 | — |
| 35 | D19 | — |
| 38 | D20 | J4.5 |
| 40 | D21 | J4.6 |
| 15 | D22 | — |
| 16 | D23 | — |
| 18 | D24 | — |
| 22 | D25 | — |
| 37 | D26 | — |
| 13 | D27 | — |
| 14 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 20 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 25 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 30 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 34 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 39 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 6 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 9 | GND | C1.2, C3.2, J1.1, J5.3, J5.4, J6.1, J7.1, J8.1, U2.2 (GND) |
| 28 | ID_SCL | — |
| 27 | ID_SDA | — |
| 21 | MISO | J3.2 |
| 19 | MOSI | J3.1 |
| 1 | — | — |
| 17 | — | — |
| 10 | RX | J2.2 |
| 23 | SCK | J3.3 |
| 5 | SCL | J1.4, J6.4, J7.4, J8.4, J12.2 |
| 3 | SDA | J1.3, J6.3, J7.3, J8.3, J12.1 |
| 8 | TX | J2.1 |
