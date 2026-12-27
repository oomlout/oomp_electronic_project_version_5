# XBEE3 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Digital I/O

Connect external digital inputs or outputs · Exposes D1, D7, D8, D9, D10, D11, D12 and more · connects to U1 XBEE3_Micro / J3 QWIIC_CONNECTORJS-1MM

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | D1 | J3.4, U1.P$30 (D1/A1/SCL) |
| 5 | D7 | U1.P$24 (D7/~{CTS}) |
| 6 | D8 | U1.P$9 (D8/~{DTR}/SLP_RQ), U4.23 (DTR) |
| 7 | D9 | U1.P$25 (D9/ON/~{SLP}) |
| 8 | D10 | U1.P$7 (D10/PWM0/RSSI) |
| 12 | D11 | J3.3, U1.P$8 (D11/PWM1/SDA) |
| 9 | D12 | U1.P$5 (D12) |
| 4 | D17 | U1.P$14 (D17/~{SS}) |
| 10 | D19 | U1.P$11 (D19/~{ATNN}/~{BT_MODE}) |
| 2 | EN | R8.2, U3.3 (EN) |
| 1 | V_BATT | C6.1, J4.2 (+), Q1.3 (D), U2.3 (VBAT) |
| 3 | V_USB | C19.1, D2.A, J5.VBUS, Q1.1 (G), R2.1, R3.1, R7.2, U2.4 (VIN) |

## J2 · SPI access

Access the synchronous serial bus · Exposes 3.3V, A0, A2, A3, D4, D5, D6 and more · connects to U1 XBEE3_Micro / U4 CP210X

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C10.1, J3.2, R1.1, R5.2, R9.1, U1.P$2 (VCC), U3.5 (OUT), U4.5 (VIO), U4.6 (VDD) |
| 5 | A0 | U1.P$31 (D0/A0) |
| 6 | A2 | U1.P$29 (D2/A2) |
| 7 | A3 | U1.P$28 (D3/A3) |
| 8 | D4 | R4.1, U1.P$23 (D4) |
| 9 | D5 | S2.2, U1.P$26 (D5/ASSOCIATE) |
| 10 | D6 | U1.P$27 (D6/~{RTS}), U4.19 (RTS) |
| 15 | D13 | U1.P$3 (D13/DOUT), U4.20 (RXD) |
| 14 | D14 | U1.P$4 (D14/DIN), U4.21 (TXD) |
| 16 | GND | C1.2, C2.2, C6.2, C7.2, C10.2, C19.2, D3.C, D4.C, J3.1, J4.1 (-), J5.GND, R6.1 and 15 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C6.2, C7.2, C10.2, C19.2, D3.C, D4.C, J3.1, J4.1 (-), J5.GND, R6.1 and 15 more in the pin evidence |
| 13 | MISO | U1.P$16 (D15/MISO) |
| 12 | MOSI | U1.P$15 (D16/MOSI) |
| 11 | SCK | U1.P$13 (D18/SCK) |
| 3 | unconnected-(J2-Pad3) | — |
| 1 | ~{RST} | R5.1, S1.2, U1.P$6 (~{RST}) |
