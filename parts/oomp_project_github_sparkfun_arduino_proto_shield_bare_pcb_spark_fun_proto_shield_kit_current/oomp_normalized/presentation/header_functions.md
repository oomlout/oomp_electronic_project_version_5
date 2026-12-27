# Spark Fun Proto Shield Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP8 · Arduino prototype I/O

Digital and analog positions share the rows with SCL, SDA, RX, TX and reset.

[Highlight B80](functional_blocks.html#B80) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3 | JP11.5 |
| 5V | 5V | ICSP0.2, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1, UNK5V_RAIL0.1, UNK5V_RAIL0.2, UNK5V_RAIL0.3, UNK5V_RAIL0.4, UNK5V_RAIL0.5, UNK5V_RAIL0.6, UNK5V_RAIL0.7 |
| A1 | A1 | JP10.5 |
| A2 | A2 | JP10.4 |
| A5 | A5 | JP10.1 |
| AREF | AREF | JP1.8 |
| D2 | D2 | JP12.3 |
| D3 | D3 | JP12.4 |
| D4 | D4 | JP12.5 |
| D5 | D5 | JP12.6 |
| D6 | D6 | JP12.7 |
| D7 | D7 | JP12.8 |
| D8 | D8 | JP1.1 |
| D9 | D9 | JP1.2 |
| D10 | D10 | JP1.3, SJ2.2 |
| D11 | D11 | JP1.4, SJ1.2 |
| D12 | D12 | JP1.5 |
| D13 | D13 | JP1.6 |
| GND@0 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 11 more in the pin evidence |
| GND@1 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 11 more in the pin evidence |
| GND@2 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 11 more in the pin evidence |
| A4 | Net-(JP10-Pad2) | JP10.2 |
| A3 | Net-(JP10-Pad3) | JP10.3 |
| A0 | Net-(JP10-Pad6) | JP10.6 |
| IOREF | Net-(JP11-Pad7) | JP11.7 |
| RES | RESET | ICSP0.5, JP11.6, S4.3 (2) |
| RX | RX | JP12.1 |
| SCL | SCL | JP1.10 |
| SDA | SDA | JP1.9 |
| TX | TX | JP12.2 |
| VIN | VIN | JP11.1 |

## JP2 · Serial access

RX and TX share supply and ground contacts. Check the NC positions.

[Highlight B81](functional_blocks.html#B81) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 13 more in the pin evidence |
| 1 | NC1 | JP7.1 |
| 6 | NC2 | JP7.6 |
| 5 | RX-I | JP7.5, SJ1.1 |
| 4 | TX-O | JP7.4, SJ2.1 |
| 2 | VCC | JP7.2, SJ4.1 |

## GND0 · Ground access

Shared contacts on GND.

[Highlight B82](functional_blocks.html#B82) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7 and 13 more in the pin evidence |

## JP_2 · Control contacts

D2_NC reaches the R4 bias branch.

[Highlight B83](functional_blocks.html#B83) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D2_NC | R4.P$1 (1), SW2.3 (2) |

## JP_3 · LED contacts

The JP3 and JP4 nets reach L1 and L2.

[Highlight B84](functional_blocks.html#B84) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | JP3 | L1.A |

## JP_4 · LED contacts

The JP3 and JP4 nets reach L1 and L2.

[Highlight B85](functional_blocks.html#B85) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | JP4 | L2.A |

## UNK5V0 · Power rails

Shared contacts on 5V.

[Highlight B86](functional_blocks.html#B86) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V_RAIL0.1, UNK5V_RAIL0.2, UNK5V_RAIL0.3, UNK5V_RAIL0.4, UNK5V_RAIL0.5, UNK5V_RAIL0.6, UNK5V_RAIL0.7 |

## GND_RAIL_2 · Ground access

Shared contacts on GND.

[Highlight B87](functional_blocks.html#B87) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, ICSP0.6, JP1.7, JP2.3, JP7.3 and 11 more in the pin evidence |
| 2 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, ICSP0.6, JP1.7, JP2.3, JP7.3 and 11 more in the pin evidence |
| 3 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, ICSP0.6, JP1.7, JP2.3, JP7.3 and 11 more in the pin evidence |

## VDD_RAIL0 · Common prototyping strip

4 contacts share one net without a remote component

[Highlight B88](functional_blocks.html#B88) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | — |
| 2 | VDD | — |
| 3 | VDD | — |
| 4 | VDD | — |

## JP10 · Host breakout

A1, A2 and A5 share the six-pin host row.

[Highlight B89](functional_blocks.html#B89) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A1 | JP8.A1 |
| 4 | A2 | JP8.A2 |
| 1 | A5 | JP8.A5 |
| 2 | Net-(JP10-Pad2) | JP8.A4 |
| 3 | Net-(JP10-Pad3) | JP8.A3 |
| 6 | Net-(JP10-Pad6) | JP8.A0 |

## JP7 · Serial access

RX and TX share supply and ground contacts. Check the NC positions.

[Highlight B90](functional_blocks.html#B90) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 13 more in the pin evidence |
| 1 | NC1 | JP2.1 |
| 6 | NC2 | JP2.6 |
| 5 | RX-I | JP2.5, SJ1.1 |
| 4 | TX-O | JP2.4, SJ2.1 |
| 2 | VCC | JP2.2, SJ4.1 |

## GND_RAIL_1 · Ground access

Shared contacts on GND.

[Highlight B91](functional_blocks.html#B91) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |
| 2 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |
| 3 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |
| 4 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |
| 5 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |
| 6 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |
| 7 | GND | GND0.1, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6, JP1.7, JP2.3, JP7.3, JP8.GND@0 (GND), JP8.GND@1 (GND), JP8.GND@2 (GND), JP11.2 and 7 more in the pin evidence |

## UNK5V_RAIL0 · Power rails

Shared contacts on 5V.

[Highlight B92](functional_blocks.html#B92) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |
| 2 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |
| 3 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |
| 4 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |
| 5 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |
| 6 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |
| 7 | 5V | ICSP0.2, JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1 |

## JP11 · Power and control

VIN, ground, reset and host supplies share this row.

[Highlight B93](functional_blocks.html#B93) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3 | JP8.3.3V |
| 4 | 5V | ICSP0.2, JP8.5V, R4.P$2 (2), SJ4.2, UNK5V0.1, UNK5V_RAIL0.1, UNK5V_RAIL0.2, UNK5V_RAIL0.3, UNK5V_RAIL0.4, UNK5V_RAIL0.5, UNK5V_RAIL0.6, UNK5V_RAIL0.7 |
| 2 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 12 more in the pin evidence |
| 3 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 12 more in the pin evidence |
| 8 | NC3 | — |
| 7 | Net-(JP11-Pad7) | JP8.IOREF |
| 6 | RESET | ICSP0.5, JP8.RES, S4.3 (2) |
| 1 | VIN | JP8.VIN |

## JP12 · Serial and GPIO

RX/TX accompany digital contacts D2–7.

[Highlight B94](functional_blocks.html#B94) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | JP8.D2 |
| 4 | D3 | JP8.D3 (*D3) |
| 5 | D4 | JP8.D4 |
| 6 | D5 | JP8.D5 (*D5) |
| 7 | D6 | JP8.D6 (*D6) |
| 8 | D7 | JP8.D7 |
| 1 | RX | JP8.RX |
| 2 | TX | JP8.TX |

## JP1 · Host bus row

SCL/SDA and D8–13 with AREF and ground.

[Highlight B95](functional_blocks.html#B95) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | JP8.AREF |
| 1 | D8 | JP8.D8 |
| 2 | D9 | JP8.D9 (*D9) |
| 3 | D10 | JP8.D10 (*D10), SJ2.2 |
| 4 | D11 | JP8.D11 (*D11), SJ1.2 |
| 5 | D12 | JP8.D12 |
| 6 | D13 | JP8.D13 |
| 7 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, ICSP0.6 and 13 more in the pin evidence |
| 10 | SCL | JP8.SCL |
| 9 | SDA | JP8.SDA |

## ICSP0 · Programming lands

Only power and reset have peers. MISO_NC, MOSI_NC and SCK_NC end here.

[Highlight B98](functional_blocks.html#B98) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP8.5V, JP11.4, R4.P$2 (2), SJ4.2, UNK5V0.1, UNK5V_RAIL0.1, UNK5V_RAIL0.2, UNK5V_RAIL0.3, UNK5V_RAIL0.4, UNK5V_RAIL0.5, UNK5V_RAIL0.6, UNK5V_RAIL0.7 |
| 6 | GND | GND0.1, GND_RAIL_1.1, GND_RAIL_1.2, GND_RAIL_1.3, GND_RAIL_1.4, GND_RAIL_1.5, GND_RAIL_1.6, GND_RAIL_1.7, GND_RAIL_2.1, GND_RAIL_2.2, GND_RAIL_2.3, JP1.7 and 13 more in the pin evidence |
| 1 | MISO_NC | — |
| 4 | MOSI_NC | — |
| 5 | RESET | JP8.RES, JP11.6, S4.3 (2) |
| 3 | SCK_NC | — |
