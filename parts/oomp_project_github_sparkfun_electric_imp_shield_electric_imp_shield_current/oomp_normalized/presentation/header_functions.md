# electric imp shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino radio I/O

D0 to D13 provide digital and serial routing alongside A0 to A5, reset and supply rails.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V-A | JP3.5 |
| 5V | 5V | C3.A (+), JP3.4, R3.2, R10.2, U3.1 (IN), U3.3 (EN) |
| A0 | A0 | JP5.6, SJ3.1 |
| A1 | A1 | JP5.5 |
| A2 | A2 | JP5.4 |
| A3 | A3 | JP5.3 |
| A4 | A4 | JP5.2 |
| A5 | A5 | JP5.1 |
| AREF | AREF | JP6.8 |
| RX | D0 | JP4.1, SJ1.3 |
| TX | D1 | JP4.2, SJ2.3 |
| D2 | D2 | JP4.3 |
| D3 | D3 | JP4.4 |
| D4 | D4 | JP4.5 |
| D5 | D5 | JP4.6 |
| D6 | D6 | JP4.7 |
| D7 | D7 | JP4.8 |
| D8 | D8 | JP6.1, SJ1.1 |
| D9 | D9 | JP6.2, SJ2.1 |
| D10 | D10 | JP6.3 |
| D11 | D11 | JP6.4 |
| D12 | D12 | JP6.5 |
| D13 | D13 | JP6.6 |
| GND@0 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP3.2, JP3.3, JP6.7, JP7.1, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2) and 2 more in the pin evidence |
| GND@1 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP3.2, JP3.3, JP6.7, JP7.1, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2) and 2 more in the pin evidence |
| GND@2 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP3.2, JP3.3, JP6.7, JP7.1, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2) and 2 more in the pin evidence |
| RES | RESET | JP3.6 |
| VIN | VIN | JP3.1 |

## JP1 · I²C access

SCL/SDA reach the Arduino.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCL | JP6.10 |
| 2 | SDA | JP6.9 |

## JP2 · Host breakout

Two contacts parallel positions 7 and 8 of JP3.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | JP3.7 |
| 2 | Net-(JP2-Pad2) | JP3.8 |

## JP5 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | SJ3.1, U2.A0 |
| 5 | A1 | U2.A1 |
| 4 | A2 | U2.A2 |
| 3 | A3 | U2.A3 |
| 2 | A4 | U2.A4 |
| 1 | A5 | U2.A5 |

## JP3 · Power and control

3.3V-A, 5V, VIN and reset reach the host.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V-A | U2.3.3V |
| 4 | 5V | C3.A (+), R3.2, R10.2, U2.5V, U3.1 (IN), U3.3 (EN) |
| 2 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP6.7, JP7.1, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2), U2.GND@0 (GND), U2.GND@1 (GND) and 3 more in the pin evidence |
| 3 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP6.7, JP7.1, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2), U2.GND@0 (GND), U2.GND@1 (GND) and 3 more in the pin evidence |
| 7 | Net-(JP2-Pad1) | JP2.1 |
| 8 | Net-(JP2-Pad2) | JP2.2 |
| 6 | RESET | U2.RES |
| 1 | VIN | U2.VIN |

## JP4 · Digital and serial

D0 and D1 can route RX and TX through SJ1/2 alongside D2–7.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | SJ1.3, U2.RX |
| 2 | D1 | SJ2.3, U2.TX |
| 3 | D2 | U2.D2 |
| 4 | D3 | U2.D3 (*D3) |
| 5 | D4 | U2.D4 |
| 6 | D5 | U2.D5 (*D5) |
| 7 | D6 | U2.D6 (*D6) |
| 8 | D7 | U2.D7 |

## JP7 · Module contacts

PIN5 and PIN7 reach serial translators. CD and other module contacts share the row.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, C5.A (+), Q2.1 (G), Q3.1 (G), R1.2, R2.2, R6.2, R7.1, R8.1, R9.1, U1.4 (VDD) and 2 more in the pin evidence |
| 3 | CD | SJ3.2, U1.CD |
| 1 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP3.2, JP3.3, JP6.7, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2), U2.GND@0 (GND) and 4 more in the pin evidence |
| 9 | PIN1 | U1.1 (1(CLK2/CTS1/TX3/SCL2)) |
| 8 | PIN2 | U1.2 (2(MISO1/MOSI2/RTS1/RX3/SDA2)) |
| 7 | PIN5 | Q2.2 (S), R2.1, U1.5 (5(SCLK1/SCLK2/TX2)) |
| 6 | PIN7 | Q3.2 (S), R6.1, U1.7 (7(MOSI1/MISO2/RX2)) |
| 5 | PIN8 | SJ4.1, U1.8 (8(MOSI2/TX1/SCL1)) |
| 4 | PIN9 | SJ5.1, U1.9 (9(MISO2/RX1/SDA1)) |

## JP6 · Arduino bus row

SCL/SDA and D8–13. D8 and D9 can reach RX and TX through SJ1/2.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | U2.AREF |
| 1 | D8 | SJ1.1, U2.D8 |
| 2 | D9 | SJ2.1, U2.D9 (*D9) |
| 3 | D10 | U2.D10 (*D10) |
| 4 | D11 | U2.D11 (*D11) |
| 5 | D12 | U2.D12 |
| 6 | D13 | U2.D13 |
| 7 | GND | C1.2, C3.C (-), C4.2, C5.C (-), JP3.2, JP3.3, JP7.1, LED3.C, U1.3 (GND), U1.SH@1 (S1), U1.SH@2 (S2), U2.GND@0 (GND) and 4 more in the pin evidence |
| 10 | SCL | JP1.1 |
| 9 | SDA | JP1.2 |
