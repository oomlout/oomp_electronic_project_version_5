# Qwiic Shield for Arduino · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino peripheral I/O

SCL_R3 and SDA_R3 share the rows with RX, TX, digital pins and IOREF.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | I2C0.2, J1.2, J6.3, J8.2, J9.2, J10.2, Q1.1 (G), Q2.1 (G) |
| 5V | 5V | J6.4 |
| A0 | A0 | J4.6 |
| A1 | A1 | J4.5 |
| A2 | A2 | J4.4 |
| A3 | A3 | J4.3 |
| AREF | AREF | J3.8 |
| D2 | D2 | J2.3 |
| D3 | D3 | J2.4 |
| D4 | D4 | J2.5 |
| D5 | D5 | J2.6 |
| D6 | D6 | J2.7 |
| D7 | D7 | J2.8 |
| D8 | D8 | J3.1 |
| D9 | D9 | J3.2 |
| D10 | D10 | J3.3 |
| D11 | D11 | J3.4 |
| D12 | D12 | J3.5 |
| D13 | D13 | J3.6 |
| GND@0 | GND | J1.1, J3.7, J6.5, J6.6, J8.1, J9.1, J10.1 |
| GND@1 | GND | J1.1, J3.7, J6.5, J6.6, J8.1, J9.1, J10.1 |
| GND@2 | GND | J1.1, J3.7, J6.5, J6.6, J8.1, J9.1, J10.1 |
| IOREF | IOREF | J6.1, R3.1, R4.1 |
| RES | RES | J6.2 |
| RX | RX | J2.1 |
| A5 | SCL_R3 | J3.10, J4.1, Q2.3 (D), R3.2 |
| SCL | SCL_R3 | J3.10, J4.1, Q2.3 (D), R3.2 |
| A4 | SDA_R3 | J3.9, J4.2, Q1.3 (D), R4.2 |
| SDA | SDA_R3 | J3.9, J4.2, Q1.3 (D), R4.2 |
| TX | TX | J2.2 |
| VIN | VIN | J6.7 |

## J4 · Host bus row

SCL_R3 and SDA_R3 share the Arduino breakout rows with host I/O.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | U1.A0 |
| 5 | A1 | U1.A1 |
| 4 | A2 | U1.A2 |
| 3 | A3 | U1.A3 |
| 1 | SCL_R3 | J3.10, Q2.3 (D), R3.2, U1.A5, U1.SCL |
| 2 | SDA_R3 | J3.9, Q1.3 (D), R4.2, U1.A4, U1.SDA |

## J6 · Power and control

IOREF, VIN, reset and supply contacts reach U1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | I2C0.2, J1.2, J8.2, J9.2, J10.2, Q1.1 (G), Q2.1 (G), U1.3.3V |
| 4 | 5V | U1.5V |
| 5 | GND | J1.1, J3.7, J8.1, J9.1, J10.1, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) |
| 6 | GND | J1.1, J3.7, J8.1, J9.1, J10.1, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) |
| 1 | IOREF | R3.1, R4.1, U1.IOREF |
| 2 | RES | U1.RES |
| 7 | VIN | U1.VIN |

## J2 · Serial and GPIO

RX/TX share D2–7 on the Arduino row.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | U1.D2 |
| 4 | D3 | U1.D3 (*D3) |
| 5 | D4 | U1.D4 |
| 6 | D5 | U1.D5 (*D5) |
| 7 | D6 | U1.D6 (*D6) |
| 8 | D7 | U1.D7 |
| 1 | RX | U1.RX |
| 2 | TX | U1.TX |

## J3 · Host bus row

SCL_R3 and SDA_R3 share the Arduino breakout rows with host I/O.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | U1.AREF |
| 1 | D8 | U1.D8 |
| 2 | D9 | U1.D9 (*D9) |
| 3 | D10 | U1.D10 (*D10) |
| 4 | D11 | U1.D11 (*D11) |
| 5 | D12 | U1.D12 |
| 6 | D13 | U1.D13 |
| 7 | GND | J1.1, J6.5, J6.6, J8.1, J9.1, J10.1, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) |
| 10 | SCL_R3 | J4.1, Q2.3 (D), R3.2, U1.A5, U1.SCL |
| 9 | SDA_R3 | J4.2, Q1.3 (D), R4.2, U1.A4, U1.SDA |
