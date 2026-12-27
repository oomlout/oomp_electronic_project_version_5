# Spark Fun Mini GPS Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Backup supply

V_BATT and ground reach the backup branch.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, D1.C, J1.6 (GND), J1.GND1 (SHIELD), J1.GND2 (SHIELD), J1.GND3 (SHIELD), J1.GND4 (SHIELD), J1.GND5 (SHIELD), J1.GND6 (SHIELD), J2.9, J3.11 and 4 more in the pin evidence |
| 2 | V_BATT | J4.5, U1.5 (VBAT) |

## J4 · GPS serial

GPS_RX and GPS_TX share GPS_CTRL, V_BATT and 3.3V.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C6.1, J1.4 (VCC), U1.2 (VCC), U2.5 (VCCA), U2.6 (OE), U3.5 (OUT) |
| 1 | GND | C5.2, C6.2, D1.C, J1.6 (GND), J1.GND1 (SHIELD), J1.GND2 (SHIELD), J1.GND3 (SHIELD), J1.GND4 (SHIELD), J1.GND5 (SHIELD), J1.GND6 (SHIELD), J2.9, J3.11 and 4 more in the pin evidence |
| 6 | GPS_CTRL | U1.6 (P_CTRL), U2.1 (A1) |
| 4 | GPS_RX | U1.4 (RX), U2.3 (A3) |
| 3 | GPS_TX | U1.3 (TX), U2.2 (A2) |
| 5 | V_BATT | J5.2, U1.5 (VBAT) |

## J2 · Host digital row

RX/0 and TX/1 reach S1 alongside contacts 4 and 5.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 2 | — |
| 7 | 3 | — |
| 6 | 4 | S1.1 |
| 5 | 5 | S1.4 |
| 4 | 6 | U2.20 (B1) |
| 3 | 7 | R1.2 |
| 2 | 8 | — |
| 1 | 9 | — |
| 9 | GND | C5.2, C6.2, D1.C, J1.6 (GND), J1.GND1 (SHIELD), J1.GND2 (SHIELD), J1.GND3 (SHIELD), J1.GND4 (SHIELD), J1.GND5 (SHIELD), J1.GND6 (SHIELD), J3.11, J4.1 and 4 more in the pin evidence |
| 11 | RX/0 | S1.3 |
| 12 | TX/1 | S1.6 |
| 10 | unconnected-(J2-Pad10) | — |

## J3 · Card and host row

Host contacts 10–13 reach the translated card path. A0–3 share the row.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 10 | U2.11 (B8) |
| 2 | 11 | U2.12 (B7) |
| 3 | 12 | U2.14 (B5) |
| 4 | 13 | U2.13 (B6) |
| 5 | A0 | — |
| 6 | A1 | — |
| 7 | A2 | — |
| 8 | A3 | — |
| 11 | GND | C5.2, C6.2, D1.C, J1.6 (GND), J1.GND1 (SHIELD), J1.GND2 (SHIELD), J1.GND3 (SHIELD), J1.GND4 (SHIELD), J1.GND5 (SHIELD), J1.GND6 (SHIELD), J2.9, J4.1 and 4 more in the pin evidence |
| 9 | VCC | C5.1, U2.16 (VCCB), U3.1 (IN), U3.3 (EN) |
| 12 | VIN | — |
| 10 | unconnected-(J3-Pad10) | — |
