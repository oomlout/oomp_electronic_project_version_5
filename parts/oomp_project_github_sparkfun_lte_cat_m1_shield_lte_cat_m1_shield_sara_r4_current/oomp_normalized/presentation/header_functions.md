# lte cat m1 shield sara r4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J10 · I2C taps

SCL-QWIIC and SDA-QWIIC join J3 and U4. The pair omits power and ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL-QWIIC | J3.4, U4.8 (SCL_B) |
| 1 | SDA-QWIIC | J3.3, U4.1 (SDA_B) |

## J5 · Host serial

RX-ARDUINO and TX-ARDUINO join S1 and U1. Check IOREF before connecting.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.2, D4.C and 91 more in the pin evidence |
| 4 | IOREF | B1.IOREF, C2.1, JP1.2, U1.14 (VCCB), U4.7 (VCCB) |
| 2 | RX-ARDUINO | S1.2, U1.12 (B2) |
| 3 | TX-ARDUINO | S1.5, U1.11 (B3) |
| 5 | unconnected-(J5-CTS-Pad5) | — |
| 1 | unconnected-(J5-DTR-Pad1) | — |

## J4 · Modem GPIO

GPIO3-QWIIC reaches U1 for translation to GPIO3-CELL.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO3-QWIIC | U1.13 (B1) |

## J11 · Battery access

V_BATT and ground parallel J2 and the U3 charge path.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.2, D4.C and 91 more in the pin evidence |
| 2 | V_BATT | C5.1, J2.2 (+), Q1.3 (D), U3.3 (VBAT) |

## J6 · Modem handshakes

DCD, DSR and RTS reach U6. Check JP4 to ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DCD | U6.8 (DCD) |
| 1 | DSR | U6.6 (DSR) |
| 3 | RTS | JP4.2, U6.10 (RTS) |

## J7 · Modem handshakes

CTS, DTR and RI reach U6. Check JP5 to ground.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CTS | U6.11 (CTS) |
| 2 | DTR | JP5.2, U6.9 (DTR) |
| 1 | RI | U6.7 (RI) |

## B1 · Uno modem shield

S1 selects hard or soft serial to U1. JP2 and JP3 couple D5/D6 to power and reset. Verify JP1 IOREF.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | ARDUINO-3.3V | JP1.3 |
| 5V | ARDUINO-5V | JP1.1, S2.2, S2.5 |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.2, D4.C, J1.GND, J2.1 (-), J3.1 and 89 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.2, D4.C, J1.GND, J2.1 (-), J3.1 and 89 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D1.2, D4.C, J1.GND, J2.1 (-), J3.1 and 89 more in the pin evidence |
| RX | HARDRX-ARDUINO | S1.1 |
| TX | HARDTX-ARDUINO | S1.4 |
| IOREF | IOREF | C2.1, J5.4 (VCC), JP1.2, U1.14 (VCCB), U4.7 (VCCB) |
| D5 | Net-(B1-*D5) | JP2.1 |
| D6 | Net-(B1-*D6) | JP3.1 |
| D8 | SOFTRX-ARDUINO | S1.3 |
| D9 | SOFTTX-ARDUINO | S1.6 |
| D3 | unconnected-(B1-*D3-PadD3) | — |
| D10 | unconnected-(B1-*D10-PadD10) | — |
| D11 | unconnected-(B1-*D11-PadD11) | — |
| A0 | unconnected-(B1-PadA0) | — |
| A1 | unconnected-(B1-PadA1) | — |
| A2 | unconnected-(B1-PadA2) | — |
| A3 | unconnected-(B1-PadA3) | — |
| A4 | unconnected-(B1-PadA4) | — |
| A5 | unconnected-(B1-PadA5) | — |
| AREF | unconnected-(B1-PadAREF) | — |
| D2 | unconnected-(B1-PadD2) | — |
| D4 | unconnected-(B1-PadD4) | — |
| D7 | unconnected-(B1-PadD7) | — |
| D12 | unconnected-(B1-PadD12) | — |
| D13 | unconnected-(B1-PadD13) | — |
| RES | unconnected-(B1-PadRES) | — |
| SCL | unconnected-(B1-PadSCL) | — |
| SDA | unconnected-(B1-PadSDA) | — |
| VIN | unconnected-(B1-PadVIN) | — |
