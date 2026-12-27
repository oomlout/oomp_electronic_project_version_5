# GPS Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Arduino GPS serial

HW_RX and HW_TX share the rows with D8_SW_RX and D9_SW_TX for serial routing.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3VIN | JP3.5 |
| 5V | 5V | C1.1, JP3.4, SJ1.3, SJ3.3, U1.1 (IN), U1.3 (EN) |
| D8 | D8_SW_RX | JP14.1, SJ4.1 |
| D9 | D9_SW_TX | JP14.2, SJ5.1 |
| D10 | D10 | JP14.3, SJ6.2 |
| D11 | D11 | JP14.4, SJ10.3 |
| D12 | D12 | JP14.5, SJ8.3 |
| D13 | D13 | JP14.6, SJ7.3 |
| GND@0 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), JP3.2, JP3.3, JP10.1 and 19 more in the pin evidence |
| GND@1 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), JP3.2, JP3.3, JP10.1 and 19 more in the pin evidence |
| GND@2 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), JP3.2, JP3.3, JP10.1 and 19 more in the pin evidence |
| GND_ICSP | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), JP3.2, JP3.3, JP10.1 and 19 more in the pin evidence |
| RX | HW_RX | JP13.1, S2.1 |
| TX | HW_TX | JP13.2, S2.4 |
| MISO | ICSP_MISO | SJ8.1 |
| MOSI | ICSP_MOSI | SJ10.1 |
| SCK | ICSP_SCK | SJ7.1 |
| IOREF | IOREF | C3.1, JP3.7, SJ3.2, U3.16 (VCCB) |
| D3 | Net-(J1-*D3) | JP13.4 |
| D5 | Net-(J1-*D5) | JP13.6 |
| D6 | Net-(J1-*D6) | JP13.7 |
| A0 | Net-(J1-PadA0) | JP5.6 |
| A1 | Net-(J1-PadA1) | JP5.5 |
| A2 | Net-(J1-PadA2) | JP5.4 |
| A3 | Net-(J1-PadA3) | JP5.3 |
| A4 | Net-(J1-PadA4) | JP5.2 |
| A5 | Net-(J1-PadA5) | JP5.1 |
| AREF | Net-(J1-PadAREF) | JP14.8 |
| D2 | Net-(J1-PadD2) | JP13.3 |
| D4 | Net-(J1-PadD4) | JP13.5 |
| D7 | Net-(J1-PadD7) | JP13.8 |
| SCL | Net-(J1-PadSCL) | JP14.10 |
| SDA | Net-(J1-PadSDA) | JP14.9 |
| VIN | Net-(J1-PadVIN) | JP3.1 |
| 5V_ICSP | unconnected-(J1-5V-Pad5V_ICSP) | — |
| RES | ~{RESET} | JP3.6, S1.3 (2) |
| RST_ICSP | ~{RESET} | JP3.6, S1.3 (2) |

## JP16 · Control contacts

CD reaches the card detect contact.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CD | J2.CD1 |

## JP17 · Control contacts

HV_CS reaches SJ6 and U3.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HV_CS | SJ6.1, U3.17 (B4) |

## JP15 · Switched serial

The two S2 contacts run through SJ4/5 to D8_SW_RX and D9_SW_TX.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP15-Pad1) | S2.3, SJ4.2 |
| 2 | Net-(JP15-Pad2) | S2.6, SJ5.2 |

## JP5 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | Net-(J1-PadA0) | J1.A0 |
| 5 | Net-(J1-PadA1) | J1.A1 |
| 4 | Net-(J1-PadA2) | J1.A2 |
| 3 | Net-(J1-PadA3) | J1.A3 |
| 2 | Net-(J1-PadA4) | J1.A4 |
| 1 | Net-(J1-PadA5) | J1.A5 |

## JP3 · Power and control

IOREF, RESET, 5V and 3.3VIN reach J1.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3VIN | J1.3.3V |
| 4 | 5V | C1.1, J1.5V, SJ1.3, SJ3.3, U1.1 (IN), U1.3 (EN) |
| 2 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 21 more in the pin evidence |
| 3 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 21 more in the pin evidence |
| 7 | IOREF | C3.1, J1.IOREF, SJ3.2, U3.16 (VCCB) |
| 1 | Net-(J1-PadVIN) | J1.VIN |
| 6 | ~{RESET} | J1.RES (~{RST}), J1.RST_ICSP (~{RST}), S1.3 (2) |

## JP13 · Serial access

HW_RX and HW_TX share host digital lines and reach S2.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HW_RX | J1.RX, S2.1 |
| 2 | HW_TX | J1.TX, S2.4 |
| 4 | Net-(J1-*D3) | J1.D3 (*D3) |
| 6 | Net-(J1-*D5) | J1.D5 (*D5) |
| 7 | Net-(J1-*D6) | J1.D6 (*D6) |
| 3 | Net-(J1-PadD2) | J1.D2 |
| 5 | Net-(J1-PadD4) | J1.D4 |
| 8 | Net-(J1-PadD7) | J1.D7 |

## JP21 · GPS interface

GPS_RX/TX, FIX, reset and PPS reach U2. V_BATT reaches the backup branch.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, J2.VCC, R2.2, R3.2, SJ1.1, SJ2.1, SJ3.1, SJ11.1, U1.5 (OUT), U2.1 (DC_IN), U3.5 (VCCA) and 1 more in the pin evidence |
| 8 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 22 more in the pin evidence |
| 3 | GPS_FIX | SJ9.2, U2.5 (3D_FIX) |
| 6 | GPS_RST | U2.13 (RESET) |
| 5 | GPS_RX | U2.10 (RX), U3.9 (A7) |
| 4 | GPS_TX | U2.9 (TX), U3.10 (A8) |
| 7 | PPS | U2.12 (1PPS) |
| 2 | V_BATT | BAT1.PWR@1 (+), SJ11.2, U2.4 (VBACKUP) |

## JP1 · Selectable rail

All ten contacts share the SJ1 selected rail.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP1-Pad1) | SJ1.2 |
| 10 | Net-(JP1-Pad1) | SJ1.2 |
| 2 | Net-(JP1-Pad1) | SJ1.2 |
| 3 | Net-(JP1-Pad1) | SJ1.2 |
| 4 | Net-(JP1-Pad1) | SJ1.2 |
| 5 | Net-(JP1-Pad1) | SJ1.2 |
| 6 | Net-(JP1-Pad1) | SJ1.2 |
| 7 | Net-(JP1-Pad1) | SJ1.2 |
| 8 | Net-(JP1-Pad1) | SJ1.2 |
| 9 | Net-(JP1-Pad1) | SJ1.2 |

## JP10 · Ground access

Shared contacts on GND.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 10 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 2 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 3 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 4 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 5 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 6 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 7 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 8 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |
| 9 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 13 more in the pin evidence |

## JP11 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP11-Pad1) | — |
| 2 | unconnected-(JP11-Pad2) | — |
| 3 | unconnected-(JP11-Pad3) | — |
| 4 | unconnected-(JP11-Pad4) | — |
| 5 | unconnected-(JP11-Pad5) | — |
| 6 | unconnected-(JP11-Pad6) | — |
| 7 | unconnected-(JP11-Pad7) | — |
| 8 | unconnected-(JP11-Pad8) | — |
| 9 | unconnected-(JP11-Pad9) | — |
| 10 | unconnected-(JP11-Pad10) | — |

## JP12 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP12-Pad1) | — |
| 2 | unconnected-(JP12-Pad2) | — |
| 3 | unconnected-(JP12-Pad3) | — |
| 4 | unconnected-(JP12-Pad4) | — |
| 5 | unconnected-(JP12-Pad5) | — |
| 6 | unconnected-(JP12-Pad6) | — |
| 7 | unconnected-(JP12-Pad7) | — |
| 8 | unconnected-(JP12-Pad8) | — |
| 9 | unconnected-(JP12-Pad9) | — |
| 10 | unconnected-(JP12-Pad10) | — |

## JP14 · Host digital row

D8/D9 are switched serial. D10–13 can feed SPI through the card links.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D8_SW_RX | J1.D8, SJ4.1 |
| 2 | D9_SW_TX | J1.D9 (*D9), SJ5.1 |
| 3 | D10 | J1.D10 (*D10), SJ6.2 |
| 4 | D11 | J1.D11 (*D11), SJ10.3 |
| 5 | D12 | J1.D12, SJ8.3 |
| 6 | D13 | J1.D13, SJ7.3 |
| 7 | GND | BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, D1.C, J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J1.GND_ICSP (GND), J2.GND, J2.GND1 (SHIELD) and 22 more in the pin evidence |
| 8 | Net-(J1-PadAREF) | J1.AREF |
| 10 | Net-(J1-PadSCL) | J1.SCL |
| 9 | Net-(J1-PadSDA) | J1.SDA |

## JP2 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP2-Pad1) | — |
| 2 | unconnected-(JP2-Pad2) | — |
| 3 | unconnected-(JP2-Pad3) | — |
| 4 | unconnected-(JP2-Pad4) | — |
| 5 | unconnected-(JP2-Pad5) | — |
| 6 | unconnected-(JP2-Pad6) | — |
| 7 | unconnected-(JP2-Pad7) | — |
| 8 | unconnected-(JP2-Pad8) | — |
| 9 | unconnected-(JP2-Pad9) | — |
| 10 | unconnected-(JP2-Pad10) | — |

## JP4 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP4-Pad1) | — |
| 2 | unconnected-(JP4-Pad2) | — |
| 3 | unconnected-(JP4-Pad3) | — |
| 4 | unconnected-(JP4-Pad4) | — |
| 5 | unconnected-(JP4-Pad5) | — |
| 6 | unconnected-(JP4-Pad6) | — |
| 7 | unconnected-(JP4-Pad7) | — |
| 8 | unconnected-(JP4-Pad8) | — |
| 9 | unconnected-(JP4-Pad9) | — |
| 10 | unconnected-(JP4-Pad10) | — |

## JP6 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP6-Pad1) | — |
| 2 | unconnected-(JP6-Pad2) | — |
| 3 | unconnected-(JP6-Pad3) | — |
| 4 | unconnected-(JP6-Pad4) | — |
| 5 | unconnected-(JP6-Pad5) | — |
| 6 | unconnected-(JP6-Pad6) | — |
| 7 | unconnected-(JP6-Pad7) | — |
| 8 | unconnected-(JP6-Pad8) | — |
| 9 | unconnected-(JP6-Pad9) | — |
| 10 | unconnected-(JP6-Pad10) | — |

## JP7 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP7-Pad1) | — |
| 2 | unconnected-(JP7-Pad2) | — |
| 3 | unconnected-(JP7-Pad3) | — |
| 4 | unconnected-(JP7-Pad4) | — |
| 5 | unconnected-(JP7-Pad5) | — |
| 6 | unconnected-(JP7-Pad6) | — |
| 7 | unconnected-(JP7-Pad7) | — |
| 8 | unconnected-(JP7-Pad8) | — |
| 9 | unconnected-(JP7-Pad9) | — |
| 10 | unconnected-(JP7-Pad10) | — |

## JP8 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP8-Pad1) | — |
| 2 | unconnected-(JP8-Pad2) | — |
| 3 | unconnected-(JP8-Pad3) | — |
| 4 | unconnected-(JP8-Pad4) | — |
| 5 | unconnected-(JP8-Pad5) | — |
| 6 | unconnected-(JP8-Pad6) | — |
| 7 | unconnected-(JP8-Pad7) | — |
| 8 | unconnected-(JP8-Pad8) | — |
| 9 | unconnected-(JP8-Pad9) | — |
| 10 | unconnected-(JP8-Pad10) | — |

## JP9 · Unassigned lands

No signal assigned to these contacts in the source.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP9-Pad1) | — |
| 2 | unconnected-(JP9-Pad2) | — |
| 3 | unconnected-(JP9-Pad3) | — |
| 4 | unconnected-(JP9-Pad4) | — |
| 5 | unconnected-(JP9-Pad5) | — |
| 6 | unconnected-(JP9-Pad6) | — |
| 7 | unconnected-(JP9-Pad7) | — |
| 8 | unconnected-(JP9-Pad8) | — |
| 9 | unconnected-(JP9-Pad9) | — |
| 10 | unconnected-(JP9-Pad10) | — |
