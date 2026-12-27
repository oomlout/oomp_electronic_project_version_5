# XBee Explorer USB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · XBee serial and status

DIN and DOUT carry serial data. DTR, RESET, RSSI, DIO11 and DIO12 provide control and status.

[Highlight B8](functional_blocks.html#ab2406/B8) · Physical role `connector/header/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C1.A (+), C7.1, R4.1, R8.1, U2.1 (VDD), U3.5 (OUT) |
| 8 | DIN | U2.3 (DIN), U4.20 (TXD) |
| 4 | DIO11 | U2.7 (DIO11) |
| 7 | DIO12 | U2.4 (DIO12) |
| 9 | DOUT | U2.2 (DOUT), U4.4 (RXD) |
| 2 | DTR_XBEE | SJ4.2, U2.9 (DTR) |
| 1 | GND | C1.C (-), C3.2, C4.2, C5.2, C6.2, C7.2, D2.C, D4.C, S2.1, U2.10 (GND), U3.2 (GND), U4.16 (GND) and 2 more in the pin evidence |
| 11 | GND | C1.C (-), C3.2, C4.2, C5.2, C6.2, C7.2, D2.C, D4.C, S2.1, U2.10 (GND), U3.2 (GND), U4.16 (GND) and 2 more in the pin evidence |
| 3 | RES1 | U2.8 (RES) |
| 6 | RESET | S2.3 (2), U2.5 (RESET) |
| 5 | RSSI | SJ1.1, U2.6 (RSSI) |

## JP6 · XBee I/O and handshake

DIO0 through DIO5 and DIO9 expose radio I/O alongside CTS and RTS handshaking.

[Highlight B8](functional_blocks.html#ab2406/B8) · Physical role `connector/header/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5V | C5.1, R6.2, U3.1 (IN), U3.3 (EN), U4.15 (VCC), X1.VBUS |
| 9 | CTS_XBEE | SJ3.2, U2.12 (CTS) |
| 1 | DIO0 | U2.20 (DIO0) |
| 2 | DIO1 | U2.19 (DIO1) |
| 3 | DIO2 | U2.18 (DIO2) |
| 4 | DIO3 | U2.17 (DIO3) |
| 10 | DIO4 | U2.11 (DIO4) |
| 6 | DIO5 | U2.15 (DIO5) |
| 8 | DIO9 | U2.13 (DIO9) |
| 7 | RES2 | U2.14 (RES) |
| 5 | RTS_XBEE | SJ2.2, U2.16 (RTS) |
