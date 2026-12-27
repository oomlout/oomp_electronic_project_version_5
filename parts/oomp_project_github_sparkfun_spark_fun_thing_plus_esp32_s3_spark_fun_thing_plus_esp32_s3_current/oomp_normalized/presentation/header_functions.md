# SparkFun Thing Plus - ESP32-S3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U10 · Thing Plus I/O

ESP8/ESP9 join J4. ESP11 to ESP13 expose SPI separately from SDIO. ESP43/ESP44 carry serial. Check VBATT and VUSB.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C1.2, C7.1, C11.1, C13.1, JP1.2 (B), R8.1, U3.3 (3V3), U6.5 (VOUT), JP2.2 (B) |
| 11 | EN | R13.2, U6.3 (EN) |
| 3 | ESP1 | U3.5 (IOA1) |
| 4 | ESP2 | U3.6 (IOA2) |
| 5 | ESP4 | U3.8 (IOA4) |
| 6 | ESP5 | U3.9 (IOA5) |
| 7 | ESP6 | U3.10 (IOA6) |
| 8 | ESP7 | U3.11 (IOA7) |
| 1 | ESP8/SDA | U3.12 (IOA8), J4.3 (Pin_3), R15.2, U4.8 (SDA) |
| 2 | ESP9/SCL | U3.13 (IOA9), J4.4 (Pin_4), R12.2, U4.7 (SCL) |
| 24 | ESP10/A0 | U3.14 (IOA10) |
| 17 | ESP11/PICO | U3.15 (IOA11) |
| 18 | ESP12/SCK | U3.16 (IOA12) |
| 16 | ESP13/POCI | U3.17 (IOA13) |
| 23 | ESP14/A1 | U3.18 (IOA14) |
| 22 | ESP15/A2 | U3.19 (IOA15) |
| 21 | ESP16/A3 | U3.20 (IOA16) |
| 20 | ESP17/A4 | U3.21 (IOA17) |
| 19 | ESP18/A5 | U3.22 (IOA18) |
| 9 | ESP21 | U3.25 (IO21) |
| 13 | ESP42/FREE | U3.38 (IO42) |
| 14 | ESP43/TXO | U3.39 (TXD0/IO43) |
| 15 | ESP44/RXI | U3.40 (RXD0/IO44) |
| 28 | ESP~{RST} | C6.1, R8.2, SW2.1, U3.45 (EN) |
| 25 | GND | C1.1, C6.2, C7.2, C10.2, C11.2, C13.2, D1.1 (K), D5.1 (K), J1.GND, J1.S (SHIELD), R10.1, R11.2 and 49 more in the pin evidence |
| 12 | VBATT | D3.A, C2.1, C12.1, J3.2 (+), U4.2 (CELL), U4.3 (VDD), U5.3 (V_{BAT}) |
| 10 | VUSB | D2.A, J1.VBUS, U2.5 (VCC), C9.1, JP3.2 (B), U5.4 (VIN) |
| 26 | unconnected-(U10-AREF/NC-Pad26) | — |
