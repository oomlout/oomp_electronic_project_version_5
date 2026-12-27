# SparkFun Thing Plus - ESP32-C5 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U3 · Thing Plus I/O

IO23 and IO24 carry SDA and SCL. IO11 and IO12 carry UART. J4 shares PICO, POCI and SCK. Check JP11.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C3.1, D4.2 (A), JP3.1 (A), JP7.1 (A), R1.2, R5.2, R13.2, U1.2 (3V3), U2.5 (VOUT) |
| 11 | EN | R4.2, U2.3 (EN) |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.2 (GND), D2.2 (VSS) and 28 more in the pin evidence |
| 9 | IO0/~{ALRT} | JP9.2 (B), U1.6 (XTAL_32K_P/IO0) |
| 8 | IO7/SD_DET | JP10.1 (A), U1.9 (IO7) |
| 17 | IO8/PICO | J4.3 (CMD/SDI), U1.10 (IO8) |
| 16 | IO9/POCI | J4.7 (DAT0/SDO), U1.11 (IO9) |
| 18 | IO10/SCK | J4.5 (CLK/SCK), U1.12 (IO10) |
| 14 | IO11/TX | U1.25 (UART0_TX/IO11) |
| 15 | IO12/RX | U1.24 (UART0_RX/IO12) |
| 1 | IO23/SDA | J1.3 (Pin_3), R10.1, U1.21 (IO23), U6.8 (SDA) |
| 2 | IO24/SCL | J1.4 (Pin_4), R9.1, U1.23 (IO24), U6.7 (SCL) |
| 7 | IO25/CS | J4.2 (DAT3/~{CS}), U1.26 (IO25) |
| 6 | IO26/LP | JP3.3 (C), U1.27 (IO26) |
| 5 | IO27/LED | JP12.2 (B), U1.18 (IO27) |
| 4 | IO28/BOOT | SW2.2, U1.15 (IO28) |
| 24 | IOA1 | U1.7 (XTAL_32K_N/IOA1) |
| 23 | IOA2 | U1.4 (MTMS/IOA2) |
| 22 | IOA3 | U1.5 (MTDI/IOA3) |
| 21 | IOA4 | U1.17 (MTCK/IOA4) |
| 20 | IOA5 | U1.16 (MTDO/IOA5) |
| 19 | IOA6/ST | JP13.2 (B), U1.8 (IOA6) |
| 26 | Net-(JP11-B) | JP11.2 (B) |
| 12 | VBATT | C7.1, C8.1, J3.2 (+), U5.3 (V_{BAT}), U6.2 (CELL), U6.3 (VDD), U7.3 (VIN1) |
| 10 | VUSB | C6.1, D1.5 (VCC), D6.2 (A), J2.VBUS, U5.4 (VIN), U7.6 (VIN2) |
| 13 | unconnected-(U3-FREEBIE-Pad13) | — |
| 3 | unconnected-(U3-GPIO6-Pad3) | — |
| 28 | ~{RST} | C1.1, R1.1, SW1.2, U1.3 (EN) |
