# Spark Fun RFM22 SHield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U4 · Arduino radio interface

3V-MISO, 5V-MOSI and 5V-SCK serve the radio alongside ARST, VCC and ground.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| D12 | 3V-MISO | U2.10 (SDO) |
| D11 | 5V-MOSI | U3.14 (6A) |
| D13 | 5V-SCK | U3.11 (5A) |
| RES | ARST | S2.3 (2) |
| GND@0 | GND | C1.C (-), C2.2, C3.2, C4.2, LED1.C, R1.1, S2.1, U1.2 (GND), U2.16 (GND), U2.2 (GND), U2.9 (GND), U3.8 (GND) |
| GND@1 | GND | C1.C (-), C2.2, C3.2, C4.2, LED1.C, R1.1, S2.1, U1.2 (GND), U2.16 (GND), U2.2 (GND), U2.9 (GND), U3.8 (GND) |
| GND@2 | GND | C1.C (-), C2.2, C3.2, C4.2, LED1.C, R1.1, S2.1, U1.2 (GND), U2.16 (GND), U2.2 (GND), U2.9 (GND), U3.8 (GND) |
| D2 | Net-(SJ4-Pad1) | SJ4.1 |
| D3 | Net-(U4-*D3) | SJ3.1 |
| D10 | Net-(U4-*D10) | SJ1.1 |
| 5V | VCC | U1.1 (IN), U1.3 (EN) |
| D5 | unconnected-(U4-*D5-PadD5) | — |
| D6 | unconnected-(U4-*D6-PadD6) | — |
| D9 | unconnected-(U4-*D9-PadD9) | — |
| 3.3V | unconnected-(U4-Pad3.3V) | — |
| A0 | unconnected-(U4-PadA0) | — |
| A1 | unconnected-(U4-PadA1) | — |
| A2 | unconnected-(U4-PadA2) | — |
| A3 | unconnected-(U4-PadA3) | — |
| A4 | unconnected-(U4-PadA4) | — |
| A5 | unconnected-(U4-PadA5) | — |
| AREF | unconnected-(U4-PadAREF) | — |
| D4 | unconnected-(U4-PadD4) | — |
| D7 | unconnected-(U4-PadD7) | — |
| D8 | unconnected-(U4-PadD8) | — |
| RX | unconnected-(U4-PadRX) | — |
| TX | unconnected-(U4-PadTX) | — |
| VIN | unconnected-(U4-PadVIN) | — |

## JP2 · Antenna feed

ANT reaches U2 directly.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U2-ANT) | U2.1 (ANT) |

## JP1 · Control contacts

5V-NSEL reaches a selectable radio branch.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V-NSEL | SJ1.2, U3.9 (4A) |

## JP3 · Control contacts

SDN reaches a selectable radio branch.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SDN | SJ2.1 |

## JP4 · Control contacts

3V-GPIO2 reaches a selectable radio branch.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V-GPIO2 | SJ3.2, U2.8 (GPIO2) |

## JP5 · Power rails

Shared contacts on 3.3V.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, C3.1, R2.2, U1.5 (OUT), U2.5 (VCC), U3.1 (VCC) |

## JP6 · Control contacts

3V-NIRQ reaches a selectable radio branch.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V-NIRQ | SJ4.2, U2.14 (NIRQ) |
