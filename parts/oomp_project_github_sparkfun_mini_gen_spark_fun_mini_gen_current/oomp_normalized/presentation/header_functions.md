# Spark Fun Mini Gen · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Waveform output

OUT from U4 with DGND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DGND | C1.C (-), C2.C (-), C3.2, C8.2, C9.1, C11.1, C13.2, C15.2, J1.P$1 (GND), J1.P$2 (GND), JP1.9, JP3.2 and 9 more in the pin evidence |
| 1 | OUT | J1.P$3 (SIGNAL), U4.6 (OUT) |

## JP1 · Power rails

Shared contacts on DGND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | DGND | C1.C (-), C2.C (-), C3.2, C8.2, C9.1, C11.1, C13.2, C15.2, J1.P$1 (GND), J1.P$2 (GND), JP2.2, JP3.2 and 9 more in the pin evidence |
| 1 | unconnected-(JP1-Pad1) | — |
| 2 | unconnected-(JP1-Pad2) | — |
| 3 | unconnected-(JP1-Pad3) | — |
| 4 | unconnected-(JP1-Pad4) | — |
| 5 | unconnected-(JP1-Pad5) | — |
| 6 | unconnected-(JP1-Pad6) | — |
| 7 | unconnected-(JP1-Pad7) | — |
| 8 | unconnected-(JP1-Pad8) | — |
| 10 | unconnected-(JP1-Pad10) | — |
| 11 | unconnected-(JP1-Pad11) | — |
| 12 | unconnected-(JP1-Pad12) | — |

## JP3 · SPI and control

SCLK, SDATA and FSYNC reach U3.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DGND | C1.C (-), C2.C (-), C3.2, C8.2, C9.1, C11.1, C13.2, C15.2, J1.P$1 (GND), J1.P$2 (GND), JP1.9, JP2.2 and 9 more in the pin evidence |
| 12 | FSYNC | U3.P$8 (FSYNC) |
| 9 | SCLK | U3.P$7 (SCLK) |
| 11 | SDATA | U3.P$6 (SDATA) |
| 4 | VIN | C1.A (+), SJ1.1, SJ1.2, U2.1 (IN), U2.3 (EN) |
| 1 | unconnected-(JP3-Pad1) | — |
| 3 | unconnected-(JP3-Pad3) | — |
| 5 | unconnected-(JP3-Pad5) | — |
| 6 | unconnected-(JP3-Pad6) | — |
| 7 | unconnected-(JP3-Pad7) | — |
| 8 | unconnected-(JP3-Pad8) | — |
| 10 | unconnected-(JP3-Pad10) | — |
