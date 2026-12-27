# Adafruit Neo Pixel Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino shield

D6 drives R1. SW1 grounds RESET. SJ1 can link the 5V contact to pixel power.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | 3V | — |
| GND | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 67 more in the pin evidence |
| GND1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 67 more in the pin evidence |
| GND2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 67 more in the pin evidence |
| D6 | N$44 | JP1.1, JP1.2, R1.2 |
| 5V | N$41 | SJ1.2 |
| RESET | N$40 | SW1.B (S), SW1.B' (S1) |
| VIN | VIN | — |
| A4 | unconnected-(U1-A4/SDA-PadA4) | — |
| A5 | unconnected-(U1-A5/SCL-PadA5) | — |
| A0 | unconnected-(U1-PadA0) | — |
| A1 | unconnected-(U1-PadA1) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D0 | unconnected-(U1-PadD0) | — |
| D1 | unconnected-(U1-PadD1) | — |
| D2 | unconnected-(U1-PadD2) | — |
| D3 | unconnected-(U1-PadD3) | — |
| D4 | unconnected-(U1-PadD4) | — |
| D5 | unconnected-(U1-PadD5) | — |
| D7 | unconnected-(U1-PadD7) | — |
| D8 | unconnected-(U1-PadD8) | — |
| D9 | unconnected-(U1-PadD9) | — |
| D10 | unconnected-(U1-PadD10) | — |
| D11 | unconnected-(U1-PadD11) | — |
| D12 | unconnected-(U1-PadD12) | — |
| D13 | unconnected-(U1-PadD13) | — |
| IOREF | unconnected-(U1-PadIOREF) | — |
| RESERVED | unconnected-(U1-PadRESERVED) | — |
| SCL | unconnected-(U1-PadSCL) | — |
| SDA | unconnected-(U1-PadSDA) | — |

## JP1 · Pixel feed

Both contacts share D6 before R1 and LED1 DI.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$44 | R1.2, U1.D6 |
| 2 | N$44 | R1.2, U1.D6 |

## JP2 · Pixel output

LED40 DO reaches this extension contact.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$42 | LED40.2-DOUT (DO) |
