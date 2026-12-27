# cryptoshield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U4 · Arduino security interface

SCL_IN and SDA_IN share the rows with reset, RX and VCCIO.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, JP3.5 and 17 more in the pin evidence |
| GND@0 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 26 more in the pin evidence |
| GND@1 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 26 more in the pin evidence |
| GND@2 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 26 more in the pin evidence |
| A4 | Net-(A4-Pad2) | A4.2 |
| A5 | Net-(A5-Pad2) | A5.2 |
| RX | RX | U3.9 (D0) |
| SCL | SCL_IN | A5.1, Q3.3 (D), R7.2 |
| SDA | SDA_IN | A4.1, Q2.3 (D), R6.2 |
| IOREF | VCCIO | C12.1, C13.1, R6.1, R7.1, U1.5 (VCC), U3.11 (5V), U3.2 (RES) |
| D3 | unconnected-(U4-*D3-PadD3) | — |
| D5 | unconnected-(U4-*D5-PadD5) | — |
| D6 | unconnected-(U4-*D6-PadD6) | — |
| D9 | unconnected-(U4-*D9-PadD9) | — |
| D10 | unconnected-(U4-*D10-PadD10) | — |
| D11 | unconnected-(U4-*D11-PadD11) | — |
| 5V | unconnected-(U4-Pad5V) | — |
| A0 | unconnected-(U4-PadA0) | — |
| A1 | unconnected-(U4-PadA1) | — |
| A2 | unconnected-(U4-PadA2) | — |
| A3 | unconnected-(U4-PadA3) | — |
| AREF | unconnected-(U4-PadAREF) | — |
| D2 | unconnected-(U4-PadD2) | — |
| D4 | unconnected-(U4-PadD4) | — |
| D7 | unconnected-(U4-PadD7) | — |
| D8 | unconnected-(U4-PadD8) | — |
| D12 | unconnected-(U4-PadD12) | — |
| D13 | unconnected-(U4-PadD13) | — |
| TX | unconnected-(U4-PadTX) | — |
| VIN | unconnected-(U4-PadVIN) | — |
| RES | ~{RESET} | U1.2 (A) |

## JP1 · RTC backup

VBAT reaches the clock backup branch.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | BAT1.PWR@1 (+), U7.6 (VBAT) |

## JP2 · Clock and status

32KHZ and SQW reach the RTC. PP also reaches S2.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 32KHZ | U7.1 (32KHZ) |
| 3 | PP | S2.3 (2), U7.4 (RST) |
| 2 | SQW | U7.3 (SQW) |

## JP3 · Bus and antenna

SCL/SDA share the row with ANT1 and ANT2 from U3.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, Q2.1 (G) and 17 more in the pin evidence |
| 2 | ANT1 | U3.3 (ANT1) |
| 1 | ANT2 | U3.4 (ANT2) |
| 6 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 28 more in the pin evidence |
| 3 | SCL | Q3.2 (S), R5.2, U5.6 (SCL), U6.2 (SCL), U7.8 (SCL), U8.6 (SCL), U9.6 (SCL) |
| 4 | SDA | Q2.2 (S), R4.2, U5.5 (SDA), U6.1 (SDA), U7.7 (SDA), U8.5 (SDA), U9.5 (SDA) |

## J1 · Unassigned debug lands

The debug footprint has no assigned nets in the available CAD.

[Highlight B33](functional_blocks.html#B33) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(J1-Pad1) | — |
| 2 | unconnected-(J1-Pad2) | — |
| 3 | unconnected-(J1-Pad3) | — |
| 4 | unconnected-(J1-Pad4) | — |
| 5 | unconnected-(J1-Pad5) | — |
| 6 | unconnected-(J1-Pad6) | — |
