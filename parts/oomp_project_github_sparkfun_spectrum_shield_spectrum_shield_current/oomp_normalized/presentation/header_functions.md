# Spectrum Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## AUDIO_IN0 · Stereo input

LEFT and RIGHT reach C1 and C3 with a common ground.

[Highlight B4](functional_blocks.html#B4) · Physical role `configuration/strap`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.1, C4.1, C5.1, C6.1, C7.2, C8.2, D1.C, JP1.SLEEVE, JP6.SLEEVE, S1.2, U1.GND@0 (GND), U1.GND@1 (GND) and 3 more in the pin evidence |
| 1 | LEFT | C1.1, JP1.TIP (LEFT), JP6.TIP (LEFT) |
| 3 | RIGHT | C3.1, JP1.RING (RIGHT), JP6.RING (RIGHT) |

## U1 · Arduino analyzer channels

ANALOG0 and ANALOG1 return measurements alongside RESET and STROBE.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| A0 | ANALOG0 | U2.3 (DCOUT) |
| A1 | ANALOG1 | U3.3 (DCOUT) |
| GND@0 | GND | AUDIO_IN0.2, C2.1, C4.1, C5.1, C6.1, C7.2, C8.2, D1.C, JP1.SLEEVE, JP6.SLEEVE, S1.2, U2.2 (GND) and 1 more in the pin evidence |
| GND@1 | GND | AUDIO_IN0.2, C2.1, C4.1, C5.1, C6.1, C7.2, C8.2, D1.C, JP1.SLEEVE, JP6.SLEEVE, S1.2, U2.2 (GND) and 1 more in the pin evidence |
| GND@2 | GND | AUDIO_IN0.2, C2.1, C4.1, C5.1, C6.1, C7.2, C8.2, D1.C, JP1.SLEEVE, JP6.SLEEVE, S1.2, U2.2 (GND) and 1 more in the pin evidence |
| D7 | Net-(JP2-Pad2) | JP2.2 |
| D8 | Net-(JP3-Pad1) | JP3.1 |
| D12 | Net-(JP3-Pad5) | JP3.5 |
| D13 | Net-(JP3-Pad6) | JP3.6 |
| RES | Net-(S1-Pad4) | S1.4 |
| D6 | Net-(U1-*D6) | JP2.1 |
| D9 | Net-(U1-*D9) | JP3.2 |
| D10 | Net-(U1-*D10) | JP3.3 |
| D11 | Net-(U1-*D11) | JP3.4 |
| D5 | RESET | U2.7 (RESET), U3.7 (RESET) |
| D4 | STROBE | U2.4 (STROBE), U3.4 (STROBE) |
| 5V | VCC | C7.1, C8.1, R1.1, R2.1, R3.2, U2.1 (VDD), U3.1 (VDD) |
| D3 | unconnected-(U1-*D3-PadD3) | — |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| A4 | unconnected-(U1-PadA4) | — |
| A5 | unconnected-(U1-PadA5) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D2 | unconnected-(U1-PadD2) | — |
| IOREF | unconnected-(U1-PadIOREF) | — |
| RX | unconnected-(U1-PadRX) | — |
| SCL | unconnected-(U1-PadSCL) | — |
| SDA | unconnected-(U1-PadSDA) | — |
| TX | unconnected-(U1-PadTX) | — |
| VIN | unconnected-(U1-PadVIN) | — |

## JP2 · Digital I/O

JP2 exposes D6 and D7 on U1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(JP2-Pad2) | U1.D7 |
| 1 | Net-(U1-*D6) | U1.D6 (*D6) |

## JP3 · Digital I/O

JP3 exposes D8–13 on U1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP3-Pad1) | U1.D8 |
| 5 | Net-(JP3-Pad5) | U1.D12 |
| 6 | Net-(JP3-Pad6) | U1.D13 |
| 2 | Net-(U1-*D9) | U1.D9 (*D9) |
| 3 | Net-(U1-*D10) | U1.D10 (*D10) |
| 4 | Net-(U1-*D11) | U1.D11 (*D11) |
