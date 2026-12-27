# Adafruit Matrix Portal M4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm both buffer variants. The 74AHCT245 value conflicts with 74LCX245 symbols in the +5V path. Confirm U2 AP2112K versus LP2985.

## JP1 · Debug and I/O

SWCLK and SWDIO reach the SAMD with reset, RXI, TXO and A1 to A4.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.2, C6.2, C10.2, C11.2, C13.1, C14.2, C15.2, C16.2, C18.1, C19.1, C20.1, CONN1.2 (V+) and 25 more in the pin evidence |
| 6 | A1 | U$1.14 (PA05/I5/AIN5/VOUT1/SERCOM0.1) |
| 5 | A2 | U$1.13 (PA04/I4/VREFB/AIN4/SERCOM0.0) |
| 4 | A3 | U$1.15 (PA06/I6/VREFC/AIN6/SERCOM0.2) |
| 3 | A4 | U$1.16 (PA07/I7/AIN7/SERCOM0.3) |
| 1 | GND | C1.2, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, C8.1, C9.2, C10.1, C11.1, C13.2 and 54 more in the pin evidence |
| 7 | RXI | U$1.2 (PA01/EINT1/SERCOM1.1) |
| 10 | SWCLK | R4.1, U$1.57 (PA30/I14/SERCOM1.2/SWCLK) |
| 9 | SWDIO | U$1.58 (PA31/I15/SERCOM1.3/SWDIO) |
| 8 | TXO | U$1.1 (PA00/EINT0/SERCOM1.0) |
| 11 | ~{RESET} | C17.2, R8.1, RST0.2 (S), U$1.52 (~{RESET}) |

## X1 · RGB matrix

CLK and six color paths reach U5. LAT and OE reach U1. Verify M1_E8 and M1_E16 mapping.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header/matrix`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | CLK | U5.12 (B7) |
| 13S | CLK | U5.12 (B7) |
| 4 | GND | C1.2, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, C8.1, C9.2, C10.1, C11.1, C13.2 and 53 more in the pin evidence |
| 4S | GND | C1.2, C2.1, C3.1, C4.2, C5.1, C6.1, C7.1, C8.1, C9.2, C10.1, C11.1, C13.2 and 53 more in the pin evidence |
| 14 | LAT | U1.13 (B6) |
| 14S | LAT | U1.13 (B6) |
| 9 | M1_A | U1.16 (B3) |
| 9S | M1_A | U1.16 (B3) |
| 10 | M1_B | U5.11 (B8) |
| 10S | M1_B | U5.11 (B8) |
| 3 | M1_B1 | U5.16 (B3) |
| 3S | M1_B1 | U5.16 (B3) |
| 7 | M1_B2 | U5.13 (B6) |
| 7S | M1_B2 | U5.13 (B6) |
| 11 | M1_C | U1.14 (B5) |
| 11S | M1_C | U1.14 (B5) |
| 12 | M1_D | U1.15 (B4) |
| 12S | M1_D | U1.15 (B4) |
| 8 | M1_E8 | SJ1.1 |
| 8S | M1_E8 | SJ1.1 |
| 16 | M1_E16 | SJ1.3 |
| 16S | M1_E16 | SJ1.3 |
| 2 | M1_G1 | U5.17 (B2) |
| 2S | M1_G1 | U5.17 (B2) |
| 6 | M1_G2 | U5.15 (B4) |
| 6S | M1_G2 | U5.15 (B4) |
| 1 | M1_R1 | U5.18 (B1) |
| 1S | M1_R1 | U5.18 (B1) |
| 5 | M1_R2 | U5.14 (B5) |
| 5S | M1_R2 | U5.14 (B5) |
| 15 | OE | U1.11 (B8) |
| 15S | OE | U1.11 (B8) |
