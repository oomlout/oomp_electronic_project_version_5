# Spark Fun Pi AVR Programmer HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · AVR target

BRD_MOSI, BRD_MISO, BRD_SCK and BRD_RST reach U2. Check VCC_T.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BRD_MISO | U2.9 (3Z) |
| 1 | BRD_MOSI | U2.10 (4Z) |
| 4 | BRD_RST | U2.3 (2Z) |
| 3 | BRD_SCK | U2.2 (1Z) |
| 5 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 15 more in the pin evidence |
| 6 | VCC_T | JP5.2 |

## J1 · Pi programmer control

SCK, MOSI, MISO, RST and PGM_CTRL serve programming. RXI and TXO have no other endpoint.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C3.1, C6.+, JP1.2, Q1.1 (G), Q2.1 (G), Q3.1 (G), Q4.1 (G), Q5.1 (G), R1.2, R7.1, R10.1 and 6 more in the pin evidence |
| 17 | 3.3V | C1.1, C3.1, C6.+, JP1.2, Q1.1 (G), Q2.1 (G), Q3.1 (G), Q4.1 (G), Q5.1 (G), R1.2, R7.1, R10.1 and 6 more in the pin evidence |
| 2 | 5V | JP3.2 |
| 4 | 5V | JP3.2 |
| 33 | CAPSENSE | U1.5 (OUT) |
| 24 | CE0 | — |
| 26 | CE1 | — |
| 11 | FLASH_HEX_FAIL | R2.2 |
| 31 | FLASH_HEX_PASS | R6.2 |
| 13 | FUSE_BITS_FAIL | R3.2 |
| 15 | FUSE_BITS_PASS | R4.2 |
| 14 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 20 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 25 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 30 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 34 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 39 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 6 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 9 | GND | C1.2, C3.2, C4.2, C5.-, C6.-, C7.2, D1.C, D2.C, D3.C, D4.C, D5.C, D6.C and 8 more in the pin evidence |
| 38 | GP20 | — |
| 40 | GP21 | — |
| 28 | ID_SC | — |
| 27 | ID_SD | — |
| 22 | LOCK_BITS_FAIL | R9.2 |
| 32 | LOCK_BITS_PASS | R8.2 |
| 21 | MISO | Q3.2 (S), R15.2 |
| 19 | MOSI | Q4.2 (S), R17.2 |
| 36 | PGM_CTRL | Q5.2 (S), R22.2 |
| 37 | RST | Q2.2 (S), R10.2 |
| 10 | RXI | — |
| 23 | SCK | Q1.2 (S), R13.2 |
| 5 | SCL | — |
| 7 | SCRIPT | R5.2 |
| 3 | SDA | — |
| 18 | SERIAL_UPLOAD_FAIL | R20.2 |
| 16 | SERIAL_UPLOAD_PASS | R19.2 |
| 29 | SHUTDOWN | R7.2, S1.1 |
| 8 | TXO | — |
| 12 | unconnected-(J1-GP18#-Pad12) | — |
| 35 | unconnected-(J1-GP19-Pad35) | — |
