# Spark Fun Voice Box Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino speech interface

TX and D-TX accompany RDY and speech controls. The RX label has no peer.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | — |
| A0 | A0 | — |
| A1 | A1 | — |
| A2 | A2 | — |
| A3 | A3 | — |
| A4 | A4 | — |
| A5 | A5 | — |
| AREF | AREF | — |
| D2 | D-TX | JP2.3 |
| D5 | E0 | U2.9 (E0) |
| D6 | E1 | U2.8 (E1) |
| D7 | E2 | U2.7 (E2) |
| D8 | E3 | U2.6 (E3) |
| D9 | E4 | U2.4 (E4) |
| D10 | E5 | U2.3 (E5) |
| D11 | E6 | U2.2 (E6/RC0) |
| D12 | E7 | U2.1 (E7/RC1) |
| GND@0 | GND | C2.2, C4.1, C7.1, C8.C (-), C10.2, C11.2, C12.2, IC1.4 (V-), JP3.2, JP6.SLEEVE, R4.1, R7.1 and 5 more in the pin evidence |
| GND@1 | GND | C2.2, C4.1, C7.1, C8.C (-), C10.2, C11.2, C12.2, IC1.4 (V-), JP3.2, JP6.SLEEVE, R4.1, R7.1 and 5 more in the pin evidence |
| GND@2 | GND | C2.2, C4.1, C7.1, C8.C (-), C10.2, C11.2, C12.2, IC1.4 (V-), JP3.2, JP6.SLEEVE, R4.1, R7.1 and 5 more in the pin evidence |
| D13 | RDY | U2.17 (D0/RDY) |
| RES | RESET | S1.3 (2) |
| D3 | RST | R1.1, U2.11 (RST) |
| RX | RX | — |
| D4 | SPK | LED1.A, U2.16 (D1/SPK) |
| TX | TX | JP2.1 |
| 5V | VCC | C2.1, C8.A (+), C12.1, IC1.8 (V+), R1.2, R9.1, R10.1, R14.2, U2.14 (VCC) |
| VIN | VIN | — |

## JP3 · Audio output

AUDIO reaches C9 alongside ground.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AUDIO | C9.C (-), JP6.RING (RIGHT), JP6.TIP (LEFT) |
| 2 | GND | C2.2, C4.1, C7.1, C8.C (-), C10.2, C11.2, C12.2, IC1.4 (V-), JP6.SLEEVE, R4.1, R7.1, R8.3 (CW) and 7 more in the pin evidence |
