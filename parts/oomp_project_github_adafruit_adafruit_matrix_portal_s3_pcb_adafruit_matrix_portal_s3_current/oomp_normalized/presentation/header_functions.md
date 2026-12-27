# Adafruit Matrix Portal S3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm both buffer variants. The 74AHCT245 value conflicts with 74LCX245 symbols in the +5V path. Confirm U2 AP2112K versus LP2985.

## JP1 · Serial and I/O

RXI, TXO, TXD0, BOOT0 and reset share this row with A1 through A4. Verify boot state.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.2, C10.2, C11.2, C14.2, C15.2, C18.1, C19.1, C20.1, C22.1, C23.1, C24.1, CONN1.2 (V+) and 16 more in the pin evidence |
| 6 | A1 | U3.15 (IO3) |
| 5 | A2 | U3.17 (IO9) |
| 4 | A3 | U3.18 (IO10) |
| 3 | A4 | U3.19 (IO11) |
| 10 | BOOT0 | SW1.B (S), SW1.B' (S1), U3.27 (IO0_BOOT0) |
| 1 | GND | C2.1, C3.1, C4.2, C5.1, C7.1, C10.1, C11.1, C14.1, C15.1, C17.2, C18.2, C19.2 and 59 more in the pin evidence |
| 7 | RXI | U3.12 (IO8) |
| 9 | TXD0 | U3.37 (TXD0) |
| 8 | TXO | U3.11 (IO18) |
| 11 | ~{RESET} | C17.1, R16.1, RST0.2 (S), U3.3 (EN) |

## JP3 · RGB matrix

CLK and six color paths reach U5. LAT and OE reach U1. Verify M1_E8 and M1_E16 mapping.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/matrix`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 16 | CLK | JP2.13, U5.12 (B7) |
| 5 | GND | C2.1, C3.1, C4.2, C5.1, C7.1, C10.1, C11.1, C14.1, C15.1, C17.2, C18.2, C19.2 and 59 more in the pin evidence |
| 15 | LAT | JP2.14, U1.13 (B6) |
| 12 | M1_A | JP2.9, U1.15 (B4) |
| 11 | M1_B | JP2.10, U5.11 (B8) |
| 6 | M1_B1 | JP2.3, U5.16 (B3) |
| 10 | M1_B2 | JP2.7, U5.13 (B6) |
| 14 | M1_C | JP2.11, U1.14 (B5) |
| 13 | M1_D | JP2.12, U1.16 (B3) |
| 9 | M1_E8 | JP2.8, SJ1.1 |
| 17 | M1_E16 | JP2.16, SJ1.3 |
| 3 | M1_G1 | JP2.2, U5.17 (B2) |
| 7 | M1_G2 | JP2.6, U5.15 (B4) |
| 4 | M1_R1 | JP2.1, U5.18 (B1) |
| 8 | M1_R2 | JP2.5, U5.14 (B5) |
| 18 | OE | JP2.15, U1.11 (B8) |
| 1 | unconnected-(JP3-Pad1) | — |
| 2 | unconnected-(JP3-Pad2) | — |
| 19 | unconnected-(JP3-Pad19) | — |
| 20 | unconnected-(JP3-Pad20) | — |

## JP2 · RGB matrix

CLK and six color paths reach U5. LAT and OE reach U1. Verify M1_E8 and M1_E16 mapping.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header/matrix`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | CLK | JP3.16, U5.12 (B7) |
| 4 | GND | C2.1, C3.1, C4.2, C5.1, C7.1, C10.1, C11.1, C14.1, C15.1, C17.2, C18.2, C19.2 and 59 more in the pin evidence |
| 14 | LAT | JP3.15, U1.13 (B6) |
| 9 | M1_A | JP3.12, U1.15 (B4) |
| 10 | M1_B | JP3.11, U5.11 (B8) |
| 3 | M1_B1 | JP3.6, U5.16 (B3) |
| 7 | M1_B2 | JP3.10, U5.13 (B6) |
| 11 | M1_C | JP3.14, U1.14 (B5) |
| 12 | M1_D | JP3.13, U1.16 (B3) |
| 8 | M1_E8 | JP3.9, SJ1.1 |
| 16 | M1_E16 | JP3.17, SJ1.3 |
| 2 | M1_G1 | JP3.3, U5.17 (B2) |
| 6 | M1_G2 | JP3.7, U5.15 (B4) |
| 1 | M1_R1 | JP3.4, U5.18 (B1) |
| 5 | M1_R2 | JP3.8, U5.14 (B5) |
| 15 | OE | JP3.18, U1.11 (B8) |
