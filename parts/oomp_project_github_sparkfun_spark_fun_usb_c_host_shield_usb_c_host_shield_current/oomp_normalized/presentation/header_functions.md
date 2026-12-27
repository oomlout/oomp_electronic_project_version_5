# USB C Host Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino host

PICO, SCK, CS and RESET route through U3. POCI returns from U5. INT and GPX provide status.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | 5V | S4.1, S4.4 |
| D10 | CS | R5.1, U3.5 (2A) |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.-, C8.2, C9.2, C10.2, C11.2, D1.C and 9 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.-, C8.2, C9.2, C10.2, C11.2, D1.C and 9 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.-, C8.2, C9.2, C10.2, C11.2, D1.C and 9 more in the pin evidence |
| D8 | GPX | U5.17 (GPX) |
| D9 | INT | R6.1, U5.18 (INT) |
| RES | Net-(S2-2) | S2.3 (2) |
| D11 | PICO | U3.7 (3A) |
| D12 | POCI | U5.15 (POCI) |
| D7 | RESET | R4.1, U3.9 (4A) |
| D13 | SCK | U3.3 (1A) |
| VIN | VIN | C1.1, C6.+, U2.3 (IN) |
| D3 | unconnected-(U1-*D3-PadD3) | — |
| D5 | unconnected-(U1-*D5-PadD5) | — |
| D6 | unconnected-(U1-*D6-PadD6) | — |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| A0 | unconnected-(U1-PadA0) | — |
| A1 | unconnected-(U1-PadA1) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| A4 | unconnected-(U1-PadA4) | — |
| A5 | unconnected-(U1-PadA5) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D2 | unconnected-(U1-PadD2) | — |
| D4 | unconnected-(U1-PadD4) | — |
| IOREF | unconnected-(U1-PadIOREF) | — |
| RX | unconnected-(U1-PadRX) | — |
| SCL | unconnected-(U1-PadSCL) | — |
| SDA | unconnected-(U1-PadSDA) | — |
| TX | unconnected-(U1-PadTX) | — |

## J2 · Host inputs

GPIN0 to GPIN7 reach the MAX3421 input bank.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIN0 | U5.26 (GPIN0) |
| 2 | GPIN1 | U5.27 (GPIN1) |
| 3 | GPIN2 | U5.28 (GPIN2) |
| 4 | GPIN3 | U5.29 (GPIN3) |
| 5 | GPIN4 | U5.30 (GPIN4) |
| 6 | GPIN5 | U5.31 (GPIN5) |
| 7 | GPIN6 | U5.32 (GPIN6) |
| 8 | GPIN7 | U5.1 (GPIN7) |

## J3 · Host outputs

GPOUT0 to GPOUT7 come from the MAX3421 output bank.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPOUT0 | U5.4 (GPOUT0) |
| 2 | GPOUT1 | U5.5 (GPOUT1) |
| 3 | GPOUT2 | U5.6 (GPOUT2) |
| 4 | GPOUT3 | U5.7 (GPOUT3) |
| 5 | GPOUT4 | U5.8 (GPOUT4) |
| 6 | GPOUT5 | U5.9 (GPOUT5) |
| 7 | GPOUT6 | U5.10 (GPOUT6) |
| 8 | GPOUT7 | U5.11 (GPOUT7) |
