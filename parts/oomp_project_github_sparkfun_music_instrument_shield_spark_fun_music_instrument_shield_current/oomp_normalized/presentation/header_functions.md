# Spark Fun Music Instrument Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino MIDI interface

Serial routing includes SJ1 alongside ARST, VCC and ground.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| RES | ARST | S2.3 (2) |
| GND@0 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C8.1, C9.1, C10.2, C11.2, C12.2, C13.2 and 21 more in the pin evidence |
| GND@1 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C8.1, C9.1, C10.2, C11.2, C12.2, C13.2 and 21 more in the pin evidence |
| GND@2 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C8.1, C9.1, C10.2, C11.2, C12.2, C13.2 and 21 more in the pin evidence |
| D4 | Net-(SJ1-Pad1) | SJ1.1 |
| D3 | Net-(U2-*D3) | SJ2.1 |
| 5V | VCC | R8.2, U1.1 (IN), U1.3 (EN) |
| D5 | unconnected-(U2-*D5-PadD5) | — |
| D6 | unconnected-(U2-*D6-PadD6) | — |
| D9 | unconnected-(U2-*D9-PadD9) | — |
| D10 | unconnected-(U2-*D10-PadD10) | — |
| D11 | unconnected-(U2-*D11-PadD11) | — |
| 3.3V | unconnected-(U2-Pad3.3V) | — |
| A0 | unconnected-(U2-PadA0) | — |
| A1 | unconnected-(U2-PadA1) | — |
| A2 | unconnected-(U2-PadA2) | — |
| A3 | unconnected-(U2-PadA3) | — |
| A4 | unconnected-(U2-PadA4) | — |
| A5 | unconnected-(U2-PadA5) | — |
| AREF | unconnected-(U2-PadAREF) | — |
| D2 | unconnected-(U2-PadD2) | — |
| D7 | unconnected-(U2-PadD7) | — |
| D8 | unconnected-(U2-PadD8) | — |
| D12 | unconnected-(U2-PadD12) | — |
| D13 | unconnected-(U2-PadD13) | — |
| RX | unconnected-(U2-PadRX) | — |
| TX | unconnected-(U2-PadTX) | — |
| VIN | unconnected-(U2-PadVIN) | — |

## JP3 · Stereo output

LEFT and RIGHT accompany GBUF from U3.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GBUF | R9.2, U3.42 (GBUF), U5.SLEEVE |
| 3 | LEFT | R7.2, U3.46 (LEFT), U5.TIP (LEFT) |
| 2 | RIGHT | R6.2, U3.39 (RIGHT), U5.RING (RIGHT) |
