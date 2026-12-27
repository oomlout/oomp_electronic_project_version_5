# Spark Fun Proto Shield Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | SL7.6 |
| 5 | A1 | SL7.5 |
| 4 | A2 | SL7.4 |
| 3 | A3 | SL7.3 |
| 2 | A4 | SL7.2 |
| 1 | A5 | SL7.1 |

## JP7 · Serial access

RX and TX share supply and ground contacts. Check the NC positions.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16 and 10 more in the pin evidence |
| 3 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14 and 19 more in the pin evidence |
| 1 | NC1 | — |
| 6 | NC2 | — |
| 4 | RX | JP2.1, SL5.1 |
| 5 | TX | JP2.2, SL5.2 |

## JP2 · Serial and GPIO

RX/TX accompany digital contacts D2–7.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | SL5.3 |
| 4 | D3 | SL5.4 |
| 5 | D4 | SL5.5 |
| 6 | D5 | SL5.6 |
| 7 | D6 | SL5.7 |
| 8 | D7 | SL5.8 |
| 1 | RX | JP7.4, SL5.1 |
| 2 | TX | JP7.5, SL5.2 |

## JP4 · Digital I/O

D8–13, AREF and ground reach the host rows.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | SL6.8 |
| 1 | D8 | SL6.1 |
| 2 | D9 | SL6.2 |
| 3 | D10 | SL6.3 |
| 4 | D11 | SL6.4 |
| 5 | D12 | SL6.5 |
| 6 | D13 | SL6.6 |
| 7 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15 and 19 more in the pin evidence |

## JC1 · Control contacts

RES reaches S2 and R4.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RES | R4.P$1 (1), S2.3, S2.4 |

## JC2 · LED taps

Each tap reaches one LED branch.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LED1 | LED1.A |

## JC3 · LED taps

Each tap reaches one LED branch.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LED2 | LED2.A |

## SL7 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | JP3.6 |
| 5 | A1 | JP3.5 |
| 4 | A2 | JP3.4 |
| 3 | A3 | JP3.3 |
| 2 | A4 | JP3.2 |
| 1 | A5 | JP3.1 |

## SL8 · Power and control

VIN, ground, reset and host supplies share this row.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP1.2 |
| 3 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16 and 10 more in the pin evidence |
| 4 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14 and 18 more in the pin evidence |
| 5 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14 and 18 more in the pin evidence |
| 1 | RESET | ICSP0.5, JP1.1, S1.3, S1.4 |
| 6 | VIN | JP1.6 |

## SL5 · Serial and GPIO

RX/TX accompany digital contacts D2–7.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | JP2.3 |
| 4 | D3 | JP2.4 |
| 5 | D4 | JP2.5 |
| 6 | D5 | JP2.6 |
| 7 | D6 | JP2.7 |
| 8 | D7 | JP2.8 |
| 1 | RX | JP2.1, JP7.4 |
| 2 | TX | JP2.2, JP7.5 |

## SL6 · Digital I/O

D8–13, AREF and ground reach the host rows.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | JP4.8 |
| 1 | D8 | JP4.1 |
| 2 | D9 | JP4.2 |
| 3 | D10 | JP4.3 |
| 4 | D11 | JP4.4 |
| 5 | D12 | JP4.5 |
| 6 | D13 | JP4.6 |
| 7 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14 and 19 more in the pin evidence |

## JP5 · Power rails

Shared contacts on 5V.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 10 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 11 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 12 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 13 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 14 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 15 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 16 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 2 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 3 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 4 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 5 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 6 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 7 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 8 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |
| 9 | 5V | C1.1, C2.1, ICSP0.2, JP1.3, JP7.2, R4.P$2 (2), SL8.3 |

## JP6 · Ground access

Shared contacts on GND.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 10 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 11 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 12 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 13 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 14 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 15 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 16 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 2 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 3 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 4 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 5 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 6 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 7 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 8 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |
| 9 | GND | C1.2, C2.2, ICSP0.6, JP1.4, JP1.5, JP4.7, JP7.3, R1.P$1 (1), R2.P$1 (1), S1.1, S1.2, S2.1 and 4 more in the pin evidence |

## JP1 · Power and control

VIN, ground, reset and host supplies share this row.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | SL8.2 |
| 3 | 5V | C1.1, C2.1, ICSP0.2, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.2 and 10 more in the pin evidence |
| 4 | GND | C1.2, C2.2, ICSP0.6, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16 and 18 more in the pin evidence |
| 5 | GND | C1.2, C2.2, ICSP0.6, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15, JP6.16 and 18 more in the pin evidence |
| 1 | RESET | ICSP0.5, S1.3, S1.4, SL8.1 |
| 6 | VIN | SL8.6 |

## ICSP0 · Programming lands

Only reset and power have peers. MISO, MOSI and SCK end at the programming lands.

[Highlight B21](functional_blocks.html#B21) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C1.1, C2.1, JP1.3, JP5.1, JP5.10, JP5.11, JP5.12, JP5.13, JP5.14, JP5.15, JP5.16, JP5.2 and 10 more in the pin evidence |
| 6 | GND | C1.2, C2.2, JP1.4, JP1.5, JP4.7, JP6.1, JP6.10, JP6.11, JP6.12, JP6.13, JP6.14, JP6.15 and 19 more in the pin evidence |
| 1 | MISO | — |
| 4 | MOSI | — |
| 5 | RESET | JP1.1, S1.3, S1.4, SL8.1 |
| 3 | SCK | — |
