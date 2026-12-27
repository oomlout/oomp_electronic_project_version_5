# Adafruit FT232 H Original · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$2 · FT232H data bus

D0 through D7 reach IC2 ADBUS0 through ADBUS7 including alternate TXD and RXD functions.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, IC2.40 (VREGIN), R6.2, X1.VBUS |
| 3 | D0 | IC2.13 (ADBUS0/TXD) |
| 4 | D1 | IC2.14 (ADBUS1/RXD) |
| 5 | D2 | IC2.15 (ADBUS2/RTS#) |
| 6 | D3 | IC2.16 (ADBUS3/CTS#) |
| 7 | D4 | IC2.17 (ADBUS4/DTR#) |
| 8 | D5 | IC2.18 (ADBUS5/DSR#) |
| 9 | D6 | IC2.19 (ADBUS6/DCD#) |
| 10 | D7 | IC2.20 (ADBUS7/RI#) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, IC1.2 (GND), IC2.10 (GND), IC2.11 (GND), IC2.22 (GND) and 20 more in the pin evidence |

## U$3 · FT232H auxiliary bus

C0 through C9 reach IC2 ACBUS0 through ACBUS9 for auxiliary I/O.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | C0 | IC2.21 (ACBUS0/TXDEN) |
| 2 | C1 | IC2.25 (ACBUS1) |
| 3 | C2 | IC2.26 (ACBUS2) |
| 4 | C3 | IC2.27 (ACBUS3/RXLED#) |
| 5 | C4 | IC2.28 (ACBUS4/TXLED#) |
| 6 | C5 | IC2.29 (ACBUS5) |
| 7 | C6 | IC2.30 (ACBUS6) |
| 8 | C7 | IC2.31 (ACBUS7), R6.1, R7.2 |
| 9 | C8 | IC2.32 (ACBUS8), LED2.C |
| 10 | C9 | IC2.33 (ACBUS9), LED1.C |
