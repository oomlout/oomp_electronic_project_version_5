# Spark Fun Free So C2 load · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP7 · Host row 7

D8 to D13, SCL and SDA contacts. No local device on these signal lines.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D8 | — |
| 2 | D9 | — |
| 3 | D10 | — |
| 4 | D11 | — |
| 5 | D12 | — |
| 6 | D13 | — |
| 7 | GND | J2.10, JP6.2, JP6.3, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12 and 3 more in the pin evidence |
| 10 | SCL | — |
| 9 | SDA | — |
| 8 | unconnected-(JP7-Pad8) | — |

## JP4 · Load signals

A1 drives Q1. A0 senses the divider and A2 the source. Pin 4 is GND-ISO.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | R2.1, R3.2 |
| 2 | A1 | Q1.1 (G) |
| 3 | A2 | Q1.3 (S), R1.P$2 (2) |
| 5 | A4 | — |
| 6 | A5 | — |
| 4 | GND-ISO | J1.2, R1.P$1 (1), SUPPLY2.P$2 |

## JP5 · Host row 5

D0 to D7 contacts. No local device on these signal lines.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | — |
| 2 | D1 | — |
| 3 | D2 | — |
| 4 | D3 | — |
| 5 | D4 | — |
| 6 | D5 | — |
| 7 | D6 | — |
| 8 | D7 | — |

## JP6 · Host row 6

Host rails and RESET contacts. No local device on these signal lines.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | — |
| 4 | 5V | — |
| 2 | GND | J2.10, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 3 | GND | J2.10, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 7 | VDDIO_ARDUINO | — |
| 1 | VIN | — |
| 8 | unconnected-(JP6-Pad8) | — |
| 6 | ~{RESET} | — |

## JP10 · Host row 10

P12 contacts. No local device on these signal lines.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP11.11, JP11.12, JP12.11, JP12.12 and 3 more in the pin evidence |
| 3 | P12.0 | — |
| 4 | P12.1 | — |
| 5 | P12.2 | — |
| 6 | P12.3 | — |
| 7 | P12.6 | — |
| 8 | P12.7 | — |
| 2 | VDDIOE | — |

## JP11 · Host row 11

P5 contacts. No local device on these signal lines.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 12 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 2 | P5.0 | — |
| 1 | P5.1 | — |
| 4 | P5.2 | — |
| 3 | P5.3 | — |
| 6 | P5.4 | — |
| 5 | P5.5 | — |
| 8 | P5.6 | — |
| 7 | P5.7 | — |
| 10 | VDDIOB | — |
| 9 | VDDIOB | — |

## JP12 · Host row 12

P3 shares P3.0 to P3.6 with J2.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, R2.2 and 2 more in the pin evidence |
| 12 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, R2.2 and 2 more in the pin evidence |
| 1 | P3.0 | J2.1 |
| 2 | P3.1 | J2.2 |
| 3 | P3.2 | J2.3 |
| 4 | P3.3 | J2.4 |
| 5 | P3.4 | J2.5 |
| 6 | P3.5 | J2.6 |
| 7 | P3.6 | J2.7 |
| 8 | P3.7 | — |
| 10 | VDDIOC | J2.9, VR1.P$1 (E) |
| 9 | VDDIOC | J2.9, VR1.P$1 (E) |

## JP8 · Host row 8

P0 contacts. No local device on these signal lines.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 12 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 1 | P0.0 | — |
| 2 | P0.1 | — |
| 3 | P0.2 | — |
| 4 | P0.3 | — |
| 5 | P0.4 | — |
| 6 | P0.5 | — |
| 7 | P0.6 | — |
| 8 | P0.7 | — |
| 10 | VDDIOD | — |
| 9 | VDDIOD | — |

## JP9 · Host row 9

P4 contacts. No local device on these signal lines.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 12 | GND | J2.10, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12, R2.2 and 2 more in the pin evidence |
| 2 | P4.0 | — |
| 1 | P4.1 | — |
| 4 | P4.2 | — |
| 3 | P4.3 | — |
| 6 | P4.4 | — |
| 5 | P4.5 | — |
| 8 | P4.6 | — |
| 7 | P4.7 | — |
| 10 | VDDIOA | — |
| 9 | VDDIOA | — |

## J2 · Control port

P3.0 to P3.6 reach JP12. Pin 8 takes VR1 wiper instead of P3.7.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11, JP11.12, JP12.11, JP12.12 and 3 more in the pin evidence |
| 8 | Net-(VR1-S) | VR1.P$2 (S) |
| 1 | P3.0 | JP12.1 |
| 2 | P3.1 | JP12.2 |
| 3 | P3.2 | JP12.3 |
| 4 | P3.3 | JP12.4 |
| 5 | P3.4 | JP12.5 |
| 6 | P3.5 | JP12.6 |
| 7 | P3.6 | JP12.7 |
| 9 | VDDIOC | JP12.10, JP12.9, VR1.P$1 (E) |
