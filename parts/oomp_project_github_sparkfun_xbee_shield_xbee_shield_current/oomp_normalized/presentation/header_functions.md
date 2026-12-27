# Xbee shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino XBee interface

S2 routes the shifted serial path between UART_RX/TX and D_RX/TX.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | 5V | C3.A (+), JP3.11, R6.2, R8.2, U4.1 (IN), U4.3 (EN) |
| AREF | AREF | JP4.8 |
| D2 | D_RX | JP1.1, SJ3.1 |
| D3 | D_TX | JP1.2, SJ1.1 |
| GND@0 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, JP4.7, LED1.C, LED4.C, LED5.C, S1.1, U2.10 (GND), U4.2 (GND) |
| GND@1 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, JP4.7, LED1.C, LED4.C, LED5.C, S1.1, U2.10 (GND), U4.2 (GND) |
| GND@2 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, JP4.7, LED1.C, LED4.C, LED5.C, S1.1, U2.10 (GND), U4.2 (GND) |
| D4 | Net-(JP1-Pad3) | JP1.3 |
| D7 | Net-(JP1-Pad6) | JP1.6 |
| D8 | Net-(JP4-Pad1) | JP4.1 |
| D12 | Net-(JP4-Pad5) | JP4.5 |
| D13 | Net-(JP4-Pad6) | JP4.6 |
| SDA | Net-(JP4-Pad9) | JP4.9 |
| SCL | Net-(JP4-Pad10) | JP4.10 |
| D5 | Net-(U1-*D5) | JP1.4 |
| D6 | Net-(U1-*D6) | JP1.5 |
| D9 | Net-(U1-*D9) | JP4.2 |
| D10 | Net-(U1-*D10) | JP4.3 |
| D11 | Net-(U1-*D11) | JP4.4 |
| RES | RST | C4.1, S1.3 (2) |
| RX | UART_RX | S2.1 |
| TX | UART_TX | S2.4 |
| VIN | VIN | — |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| A0 | unconnected-(U1-PadA0) | — |
| A1 | unconnected-(U1-PadA1) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| A4 | unconnected-(U1-PadA4) | — |
| A5 | unconnected-(U1-PadA5) | — |
| IOREF | unconnected-(U1-PadIOREF) | — |

## JP1 · Host serial row

D_RX and D_TX reach SJ3 and SJ1. Verify S2.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D_RX | SJ3.1, U1.D2 |
| 2 | D_TX | SJ1.1, U1.D3 (*D3) |
| 3 | Net-(JP1-Pad3) | U1.D4 |
| 6 | Net-(JP1-Pad6) | U1.D7 |
| 4 | Net-(U1-*D5) | U1.D5 (*D5) |
| 5 | Net-(U1-*D6) | U1.D6 (*D6) |

## JP4 · Host breakout

Arduino row includes AREF and ground.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | U1.AREF |
| 7 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, LED1.C, LED4.C, LED5.C, S1.1, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND) and 2 more in the pin evidence |
| 1 | Net-(JP4-Pad1) | U1.D8 |
| 5 | Net-(JP4-Pad5) | U1.D12 |
| 6 | Net-(JP4-Pad6) | U1.D13 |
| 9 | Net-(JP4-Pad9) | U1.SDA |
| 10 | Net-(JP4-Pad10) | U1.SCL |
| 2 | Net-(U1-*D9) | U1.D9 (*D9) |
| 3 | Net-(U1-*D10) | U1.D10 (*D10) |
| 4 | Net-(U1-*D11) | U1.D11 (*D11) |

## JP2 · XBee data

DIN, DOUT, DTR, reset and RSSI reach U2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.1, R3.1, R5.2, R7.2, R11.2, U2.1 (VDD), U4.5 (OUT) |
| 8 | DIN | LED3.C, Q1.2 (S), R5.1, U2.3 (DIN) |
| 4 | DIO11 | U2.7 (DIO11) |
| 7 | DIO12 | U2.4 (DIO12) |
| 9 | DOUT | LED2.C, Q2.2 (S), R7.1, U2.2 (DOUT) |
| 2 | DTR | U2.9 (DTR) |
| 1 | GND | C1.C (-), C2.2, C3.C (-), JP4.7, LED1.C, LED4.C, LED5.C, S1.1, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND), U2.10 (GND) and 1 more in the pin evidence |
| 11 | GND | C1.C (-), C2.2, C3.C (-), JP4.7, LED1.C, LED4.C, LED5.C, S1.1, U1.GND@0 (GND), U1.GND@1 (GND), U1.GND@2 (GND), U2.10 (GND) and 1 more in the pin evidence |
| 3 | RES1 | U2.8 (RES) |
| 6 | RESET | U2.5 (RESET) |
| 5 | RSSI | R4.2, U2.6 (RSSI) |

## JP3 · Digital I/O

DIO lines, CTS and RTS reach U2.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5V | C3.A (+), R6.2, R8.2, U1.5V, U4.1 (IN), U4.3 (EN) |
| 9 | CTS | U2.12 (CTS) |
| 1 | DIO0 | U2.20 (DIO0) |
| 2 | DIO1 | U2.19 (DIO1) |
| 3 | DIO2 | U2.18 (DIO2) |
| 4 | DIO3 | SJ2.2, U2.17 (DIO3) |
| 10 | DIO4 | U2.11 (DIO4) |
| 6 | DIO5 | R2.2, U2.15 (DIO5) |
| 8 | DIO9 | U2.13 (DIO9) |
| 7 | RES2 | U2.14 (RES) |
| 5 | RTS | U2.16 (RTS) |

## U2 · XBee module rows

DIN and DOUT accompany CTS, RTS, reset and digital I/O. SJ2 can couple DIO3 to RST.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.A (+), C2.1, JP2.10, Q1.1 (G), Q2.1 (G), R1.1, R3.1, R5.2, R7.2, R11.2, U4.5 (OUT) |
| 12 | CTS | JP3.9 |
| 3 | DIN | JP2.8, LED3.C, Q1.2 (S), R5.1 |
| 20 | DIO0 | JP3.1 |
| 19 | DIO1 | JP3.2 |
| 18 | DIO2 | JP3.3 |
| 17 | DIO3 | JP3.4, SJ2.2 |
| 11 | DIO4 | JP3.10 |
| 15 | DIO5 | JP3.6, R2.2 |
| 13 | DIO9 | JP3.8 |
| 7 | DIO11 | JP2.4 |
| 4 | DIO12 | JP2.7 |
| 2 | DOUT | JP2.9, LED2.C, Q2.2 (S), R7.1 |
| 9 | DTR | JP2.2 |
| 10 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, JP4.7, LED1.C, LED4.C, LED5.C, S1.1, U1.GND@0 (GND), U1.GND@1 (GND) and 2 more in the pin evidence |
| 8 | RES1 | JP2.3 |
| 14 | RES2 | JP3.7 |
| 5 | RESET | JP2.6 |
| 6 | RSSI | JP2.5, R4.2 |
| 16 | RTS | JP3.5 |
