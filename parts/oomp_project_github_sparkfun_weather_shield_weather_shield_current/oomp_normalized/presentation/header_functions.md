# Weather Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino weather sensors

HV_SCL, HV_SDA and serial pairs accompany light, wind, rain and battery sensing.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| A3 | 3.3V | C1.1, C2.1, C5.1, C7.1, C8.1, C14.A (+), J1.2 (VCC), Q1.1 (G), Q2.1 (G), R2.1, R3.1, U3.C (C1) and 4 more in the pin evidence |
| 5V | 5V | D5.C, D7.C, D9.C, R4.1, R5.1, R17.1 |
| A2 | BATT_LVL | R7.1, R8.2 |
| GND@0 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D1.C, D3.C, D6.A, D8.A and 11 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D1.C, D3.C, D6.A, D8.A and 11 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D1.C, D3.C, D6.A, D8.A and 11 more in the pin evidence |
| D5 | GRXI | S2.6 |
| D4 | GTXO | S2.3 |
| A5 | HV_SCL | Q2.3 (D), R5.2 |
| SCL | HV_SCL | Q2.3 (D), R5.2 |
| A4 | HV_SDA | Q1.3 (D), R4.2 |
| SDA | HV_SDA | Q1.3 (D), R4.2 |
| A1 | LIGHT | R10.2, U3.E (E1) |
| D12 | Net-(JP1-Pad1) | JP1.1 |
| D6 | PWR_CTL | R9.1 |
| D2 | RAIN | D5.A, D6.C, R11.1 |
| RX | RXI | S2.4 |
| D7 | STAT1 | R1.1 |
| D8 | STAT2 | R6.1 |
| TX | TXO | S2.1 |
| VIN | VIN | C13.A (+), R8.1, U6.1 (IN), U6.3 (EN) |
| A0 | WDIR | D7.A, D8.C, R13.1, R17.2 |
| D3 | WSPEED | D9.A, D10.C, R14.1 |
| D9 | unconnected-(U1-*D9-PadD9) | — |
| D10 | unconnected-(U1-*D10-PadD10) | — |
| D11 | unconnected-(U1-*D11-PadD11) | — |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D13 | unconnected-(U1-PadD13) | — |
| IOREF | unconnected-(U1-PadIOREF) | — |
| RES | unconnected-(U1-PadRES) | — |

## JP2 · Backup rail

V_BATT and ground share the backup contacts.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D1.C, D3.C, D6.A, D8.A and 13 more in the pin evidence |
| 2 | V_BATT | J1.5 (VBATT) |
