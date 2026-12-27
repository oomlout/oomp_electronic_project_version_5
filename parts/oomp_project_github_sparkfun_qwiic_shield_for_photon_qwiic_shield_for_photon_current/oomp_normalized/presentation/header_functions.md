# Qwiic Shield for Photon · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Photon I²C

SCL and SDA reach D1 and D0. Pins 1 and 2 share GND and VCC.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP1.2 (GND), JP1.21 (GND), JP1.GND@0 (GND), JP1.GND@2 (GND), JP4.1, JP4.2, JP4.3 |
| 4 | SCL | J1.4 (SCL), J2.4 (SCL), J3.4 (SCL), J4.4 (SCL), JP1.14 ((SCL)D1), JP1.D1 ((SCL)D1) |
| 3 | SDA | J1.3 (SDA), J2.3 (SDA), J3.3 (SDA), J4.3 (SDA), JP1.13 ((SDA)D0), JP1.D0 ((SDA)D0) |
| 2 | VCC | J1.2 (VCC), J2.2 (VCC), J3.2 (VCC), J4.2 (VCC), JP1.24 (+3V3), JP1.3V3 (+3V3), JP3.1, JP3.2, JP3.3 |

## JP3 · VCC taps

All assigned contacts share VCC.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | J1.2 (VCC), J2.2 (VCC), J3.2 (VCC), J4.2 (VCC), JP1.24 (+3V3), JP1.3V3 (+3V3), JP2.2 |
| 2 | VCC | J1.2 (VCC), J2.2 (VCC), J3.2 (VCC), J4.2 (VCC), JP1.24 (+3V3), JP1.3V3 (+3V3), JP2.2 |
| 3 | VCC | J1.2 (VCC), J2.2 (VCC), J3.2 (VCC), J4.2 (VCC), JP1.24 (+3V3), JP1.3V3 (+3V3), JP2.2 |

## JP4 · GND taps

All assigned contacts share GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP1.2 (GND), JP1.21 (GND), JP1.GND@0 (GND), JP1.GND@2 (GND), JP2.1 |
| 2 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP1.2 (GND), JP1.21 (GND), JP1.GND@0 (GND), JP1.GND@2 (GND), JP2.1 |
| 3 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP1.2 (GND), JP1.21 (GND), JP1.GND@0 (GND), JP1.GND@2 (GND), JP2.1 |

## JP10 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP10-Pad1) | — |
| 2 | unconnected-(JP10-Pad2) | — |
| 3 | unconnected-(JP10-Pad3) | — |
| 4 | unconnected-(JP10-Pad4) | — |
| 5 | unconnected-(JP10-Pad5) | — |
| 6 | unconnected-(JP10-Pad6) | — |
| 7 | unconnected-(JP10-Pad7) | — |
| 8 | unconnected-(JP10-Pad8) | — |
| 9 | unconnected-(JP10-Pad9) | — |

## JP7 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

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

## JP8 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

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

## JP9 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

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

## JP5 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP5-Pad1) | — |
| 2 | unconnected-(JP5-Pad2) | — |
| 3 | unconnected-(JP5-Pad3) | — |
| 4 | unconnected-(JP5-Pad4) | — |
| 5 | unconnected-(JP5-Pad5) | — |
| 6 | unconnected-(JP5-Pad6) | — |
| 7 | unconnected-(JP5-Pad7) | — |
| 8 | unconnected-(JP5-Pad8) | — |
| 9 | unconnected-(JP5-Pad9) | — |
| 10 | unconnected-(JP5-Pad10) | — |

## JP6 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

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

## JP1 · Photon host

D0/SDA and D1/SCL reach JP2. VCC and GND reach JP3 and JP4.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header/photon`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | A0 | — |
| A0 | A0 | — |
| 11 | A1 | — |
| A1 | A1 | — |
| 10 | A2 | — |
| A2 | A2 | — |
| 9 | A3 | — |
| A3 | A3 | — |
| 8 | A4 | — |
| A4 | A4 | — |
| 7 | A5 | — |
| A5 | A5 | — |
| 15 | D2 | — |
| D2 | D2 | — |
| 16 | D3 | — |
| D3 | D3 | — |
| 17 | D4 | — |
| D4 | D4 | — |
| 18 | D5 | — |
| D5 | D5 | — |
| 19 | D6 | — |
| D6 | D6 | — |
| 20 | D7 | — |
| D7 | D7 | — |
| 6 | DAC | — |
| DAC | DAC | — |
| 2 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP2.1, JP4.1, JP4.2, JP4.3 |
| 21 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP2.1, JP4.1, JP4.2, JP4.3 |
| GND@0 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP2.1, JP4.1, JP4.2, JP4.3 |
| GND@2 | GND | J1.1 (GND), J2.1 (GND), J3.1 (GND), J4.1 (GND), JP2.1, JP4.1, JP4.2, JP4.3 |
| 23 | RST | — |
| RST | RST | — |
| 4 | RX | — |
| RX | RX | — |
| 14 | SCL | J1.4 (SCL), J2.4 (SCL), J3.4 (SCL), J4.4 (SCL), JP2.4 |
| D1 | SCL | J1.4 (SCL), J2.4 (SCL), J3.4 (SCL), J4.4 (SCL), JP2.4 |
| 13 | SDA | J1.3 (SDA), J2.3 (SDA), J3.3 (SDA), J4.3 (SDA), JP2.3 |
| D0 | SDA | J1.3 (SDA), J2.3 (SDA), J3.3 (SDA), J4.3 (SDA), JP2.3 |
| 3 | TX | — |
| TX | TX | — |
| 22 | VBAT | — |
| VBAT | VBAT | — |
| 24 | VCC | J1.2 (VCC), J2.2 (VCC), J3.2 (VCC), J4.2 (VCC), JP2.2, JP3.1, JP3.2, JP3.3 |
| 3V3 | VCC | J1.2 (VCC), J2.2 (VCC), J3.2 (VCC), J4.2 (VCC), JP2.2, JP3.1, JP3.2, JP3.3 |
| 1 | VIN | — |
| VIN | VIN | — |
| 5 | WKP | — |
| WKP | WKP | — |
