# Variable Load · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · 5V contacts

5V to U1. GND to U1.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C2.1, C3.1, C4.1, C6.1, C7.1, C8.1, C9.1, C10.1, C14.1, F1.2, J2.2, J5.5 and 10 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 20 more in the pin evidence |

## J7 · Serial and supply

5V to U1. GND to U1. RXI to U1. TXO to U1.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C2.1, C3.1, C4.1, C6.1, C7.1, C8.1, C9.1, C10.1, C14.1, F1.2, J2.2, J5.5 and 10 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 20 more in the pin evidence |
| 2 | RXI | U1.3 (P12[4]) |
| 1 | TXO | U1.4 (P12[5]) |

## J2 · LCD row

LCD_D4 to LCD_D7 plus E, RS and RW reach U1. CONTRAST is separate.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C2.1, C3.1, C4.1, C6.1, C7.1, C8.1, C9.1, C10.1, C14.1, F1.2, J5.5, J6.2 and 10 more in the pin evidence |
| 3 | CONTRAST | R13.2, R14.1 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 20 more in the pin evidence |
| 11 | LCD_D4 | U1.49 (P0[1]) |
| 12 | LCD_D5 | U1.50 (P0[2]) |
| 13 | LCD_D6 | U1.51 (P0[3]) |
| 14 | LCD_D7 | U1.53 (P0[4]) |
| 6 | LCD_E | U1.54 (P0[5]) |
| 4 | LCD_RS | U1.55 (P0[6]) |
| 5 | LCD_RW | U1.56 (P0[7]) |
| 7 | unconnected-(J2-Pad7) | — |
| 8 | unconnected-(J2-Pad8) | — |
| 9 | unconnected-(J2-Pad9) | — |
| 10 | unconnected-(J2-Pad10) | — |
| 15 | unconnected-(J2-Pad15) | — |
| 16 | unconnected-(J2-Pad16) | — |

## J5 · SWD debug

SWDCK, SWDIO and XRES reach U1. Check the 5V pad separately from logic levels.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 5V | C2.1, C3.1, C4.1, C6.1, C7.1, C8.1, C9.1, C10.1, C14.1, F1.2, J2.2, J6.2 and 10 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 20 more in the pin evidence |
| 2 | SWDCK | U1.12 (P1[1]) |
| 1 | SWDIO | U1.11 (P1[0]) |
| 3 | XRES | U1.10 (~{XRES}) |
