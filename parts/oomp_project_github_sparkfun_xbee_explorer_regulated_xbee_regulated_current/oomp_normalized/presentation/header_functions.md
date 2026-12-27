# XBee Regulated · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · XBee serial and I/O

DIN, DOUT and DIO3 accompany 5V and GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C3.A (+), JP3.11, R6.2, R8.2, U3.1 (IN), U3.3 (EN) |
| 2 | DIN | Q1.3 (D), R6.1 |
| 1 | DIO3 | JP3.4, SJ1.2, U2.17 (DIO3) |
| 3 | DOUT | Q2.3 (D), R8.1 |
| 5 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, LED1.C, LED4.C, U2.10 (GND), U3.2 (GND) |
| 6 | GND | C1.C (-), C2.2, C3.C (-), JP2.1, JP2.11, LED1.C, LED4.C, U2.10 (GND), U3.2 (GND) |

## JP2 · Control and status

Use the control or status pins · Exposes 3.3V, DIO11, DIO12, DTR, GND, IN, OUT and more · connects to U2 XBEE-1B3 / Q1 MOSFET-NCHANNELSMD

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.1, R3.1, R5.2, R7.2, R11.2, U2.1 (VDD), U3.5 (OUT) |
| 4 | DIO11 | U2.7 (DIO11) |
| 7 | DIO12 | U2.4 (DIO12) |
| 2 | DTR | U2.9 (DTR) |
| 1 | GND | C1.C (-), C2.2, C3.C (-), JP4.5 (CTS), JP4.6 (GND), LED1.C, LED4.C, U2.10 (GND), U3.2 (GND) |
| 11 | GND | C1.C (-), C2.2, C3.C (-), JP4.5 (CTS), JP4.6 (GND), LED1.C, LED4.C, U2.10 (GND), U3.2 (GND) |
| 8 | IN | LED3.C, Q1.2 (S), R5.1, U2.3 (DIN) |
| 9 | OUT | LED2.C, Q2.2 (S), R7.1, U2.2 (DOUT) |
| 3 | RES1 | U2.8 (RES) |
| 6 | RESET | U2.5 (RESET) |
| 5 | RSSI | R4.2, U2.6 (RSSI) |

## JP3 · XBee I/O and handshake

DIO0 through DIO5 and DIO9 expose radio I/O alongside CTS and RTS handshaking.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5V | C3.A (+), JP4.4 (VCC), R6.2, R8.2, U3.1 (IN), U3.3 (EN) |
| 9 | CTS | U2.12 (CTS) |
| 1 | DIO0 | U2.20 (DIO0) |
| 2 | DIO1 | U2.19 (DIO1) |
| 3 | DIO2 | U2.18 (DIO2) |
| 4 | DIO3 | JP4.1 (DTR), SJ1.2, U2.17 (DIO3) |
| 10 | DIO4 | U2.11 (DIO4) |
| 6 | DIO5 | U2.15 (DIO5) |
| 8 | DIO9 | U2.13 (DIO9) |
| 7 | RES2 | U2.14 (RES) |
| 5 | RTS | SJ1.1, U2.16 (RTS) |
