# Proto Screwshield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$1 · Arduino prototyping rows

Analog and digital positions fan out to prototyping contacts alongside power and ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3V | 3V | JP1.2, JP8.5 |
| GND | GND | J1.1, J1.2, JP1.4, JP1.5, JP4.2, JP6.7, JP7.7, JP7.8, JP8.2, JP8.3, R1.1, R2.1 and 2 more in the pin evidence |
| GND1 | GND | J1.1, J1.2, JP1.4, JP1.5, JP4.2, JP6.7, JP7.7, JP7.8, JP8.2, JP8.3, R1.1, R2.1 and 2 more in the pin evidence |
| GND2 | GND | J1.1, J1.2, JP1.4, JP1.5, JP4.2, JP6.7, JP7.7, JP7.8, JP8.2, JP8.3, R1.1, R2.1 and 2 more in the pin evidence |
| A5 | Net-(JP2-Pad1) | JP2.1, JP7.6 |
| A4 | Net-(JP2-Pad2) | JP2.2, JP7.5 |
| A3 | Net-(JP2-Pad3) | JP2.3, JP7.4 |
| A2 | Net-(JP2-Pad4) | JP2.4, JP7.3 |
| A1 | Net-(JP2-Pad5) | JP2.5, JP7.2 |
| A0 | Net-(JP2-Pad6) | JP2.6, JP7.1 |
| D7 | Net-(JP3-Pad1) | JP3.1, JP5.8 |
| D6 | Net-(JP3-Pad2) | JP3.2, JP5.7 |
| D5 | Net-(JP3-Pad3) | JP3.3, JP5.6 |
| D4 | Net-(JP3-Pad4) | JP3.4, JP5.5 |
| D3 | Net-(JP3-Pad5) | JP3.5, JP5.4 |
| D2 | Net-(JP3-Pad6) | JP3.6, JP5.3 |
| D1 | Net-(JP3-Pad7) | JP3.7, JP5.2 |
| D0 | Net-(JP3-Pad8) | JP3.8, JP5.1 |
| AREF | Net-(JP4-Pad1) | JP4.1, JP6.8 |
| D13 | Net-(JP4-Pad3) | JP4.3, JP6.6 |
| D12 | Net-(JP4-Pad4) | JP4.4, JP6.5 |
| D11 | Net-(JP4-Pad5) | JP4.5, JP6.4 |
| D10 | Net-(JP4-Pad6) | JP4.6, JP6.3 |
| D9 | Net-(JP4-Pad7) | JP4.7, JP6.2 |
| D8 | Net-(JP4-Pad8) | JP4.8, JP6.1 |
| RESET | Net-(RESET0-S) | JP1.1, JP8.6, RESET0.1 (S), RESET0.2 (S1) |
| 5V | VCC | JP1.3, JP8.4, POWER0.A |
| VIN | VIN | JP1.6, JP8.1 |

## JP9 · LED contact

LED0 anode reaches JP9.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP9-Pad1) | LED0.A |

## W0 · Host breakout

Four auxiliary contacts map individually to CN1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(CN1-Pad1) | CN1.1 |

## X0 · Host breakout

Four auxiliary contacts map individually to CN1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(CN1-Pad2) | CN1.2 |

## Y0 · Host breakout

Four auxiliary contacts map individually to CN1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(CN1-Pad3) | CN1.3 |

## Z0 · Host breakout

Four auxiliary contacts map individually to CN1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(CN1-Pad4) | CN1.4 |

## JP2 · Host breakout

The host lines run to the 3.5 mm rows.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | JP7.6, U$1.A5 |
| 2 | Net-(JP2-Pad2) | JP7.5, U$1.A4 |
| 3 | Net-(JP2-Pad3) | JP7.4, U$1.A3 |
| 4 | Net-(JP2-Pad4) | JP7.3, U$1.A2 |
| 5 | Net-(JP2-Pad5) | JP7.2, U$1.A1 |
| 6 | Net-(JP2-Pad6) | JP7.1, U$1.A0 |

## JP8 · Power and control

3V, VCC, VIN and RESET reach the power row.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3V | JP1.2, U$1.3V |
| 2 | GND | J1.1, J1.2, JP1.4, JP1.5, JP4.2, JP6.7, JP7.7, JP7.8, R1.1, R2.1, RESET0.3 (P), RESET0.4 (P1) and 3 more in the pin evidence |
| 3 | GND | J1.1, J1.2, JP1.4, JP1.5, JP4.2, JP6.7, JP7.7, JP7.8, R1.1, R2.1, RESET0.3 (P), RESET0.4 (P1) and 3 more in the pin evidence |
| 6 | Net-(RESET0-S) | JP1.1, RESET0.1 (S), RESET0.2 (S1), U$1.RESET (/RESET) |
| 4 | VCC | JP1.3, POWER0.A, U$1.5V |
| 1 | VIN | JP1.6, U$1.VIN |

## JP3 · Host breakout

The host lines run to the 3.5 mm rows.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP3-Pad1) | JP5.8, U$1.D7 |
| 2 | Net-(JP3-Pad2) | JP5.7, U$1.D6 |
| 3 | Net-(JP3-Pad3) | JP5.6, U$1.D5 |
| 4 | Net-(JP3-Pad4) | JP5.5, U$1.D4 |
| 5 | Net-(JP3-Pad5) | JP5.4, U$1.D3 |
| 6 | Net-(JP3-Pad6) | JP5.3, U$1.D2 |
| 7 | Net-(JP3-Pad7) | JP5.2, U$1.D1 |
| 8 | Net-(JP3-Pad8) | JP5.1, U$1.D0 |

## JP4 · Host breakout

The host lines run to the 3.5 mm rows.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | J1.1, J1.2, JP1.4, JP1.5, JP6.7, JP7.7, JP7.8, JP8.2, JP8.3, R1.1, R2.1, RESET0.3 (P) and 4 more in the pin evidence |
| 1 | Net-(JP4-Pad1) | JP6.8, U$1.AREF |
| 3 | Net-(JP4-Pad3) | JP6.6, U$1.D13 |
| 4 | Net-(JP4-Pad4) | JP6.5, U$1.D12 |
| 5 | Net-(JP4-Pad5) | JP6.4, U$1.D11 |
| 6 | Net-(JP4-Pad6) | JP6.3, U$1.D10 |
| 7 | Net-(JP4-Pad7) | JP6.2, U$1.D9 |
| 8 | Net-(JP4-Pad8) | JP6.1, U$1.D8 |
