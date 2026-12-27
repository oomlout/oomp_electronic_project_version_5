# Spark Fun XBee Serial Explorer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.

## JP2 · XBee serial and status

DIN and DOUT carry serial data. DTR, RESET, RSSI, DIO11 and DIO12 provide control and status.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3.3V | C1.A (+), C2.1, R1.1, R2.2, R3.1, R6.2, R11.2, U1.16 (VCC), U2.1 (VDD), U3.2 (OUT) |
| 8 | DIN | D2.C, U1.12 (R1OUT), U2.3 (DIN) |
| 4 | DIO11 | U2.7 (DIO11) |
| 7 | DIO12 | U2.4 (DIO12) |
| 9 | DOUT | D3.C, U1.11 (T1IN), U2.2 (DOUT) |
| 2 | DTR | Q1.3 (C), R2.1, U2.9 (DTR) |
| 1 | GND | C1.C (-), C2.2, C4.2, C6.2, C7.C (-), C8.2, D4.C, D5.C, JP1.5, JP4.GND, JP4.GNDBREAK, Q1.2 (E) and 5 more in the pin evidence |
| 11 | GND | C1.C (-), C2.2, C4.2, C6.2, C7.C (-), C8.2, D4.C, D5.C, JP1.5, JP4.GND, JP4.GNDBREAK, Q1.2 (E) and 5 more in the pin evidence |
| 3 | RES1 | U2.8 (RES) |
| 6 | RESET | S3.1, S3.2 (1), U2.5 (RESET) |
| 5 | RSSI | R4.2, U2.6 (RSSI) |

## JP3 · XBee I/O and handshake

DIO0 through DIO5 and DIO9 expose radio I/O alongside CTS and RTS handshaking.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | CTS | U1.10 (T2IN), U2.12 (CTS) |
| 1 | DIO0 | U2.20 (DIO0) |
| 2 | DIO1 | U2.19 (DIO1) |
| 3 | DIO2 | U2.18 (DIO2) |
| 4 | DIO3 | U2.17 (DIO3) |
| 10 | DIO4 | U2.11 (DIO4) |
| 6 | DIO5 | U2.15 (DIO5) |
| 8 | DIO9 | U2.13 (DIO9) |
| 11 | RAW | C7.A (+), C8.1, S1.6 (4), U3.3 (IN) |
| 7 | RES2 | U2.14 (RES) |
| 5 | RTS | U1.9 (R2OUT), U2.16 (RTS) |
