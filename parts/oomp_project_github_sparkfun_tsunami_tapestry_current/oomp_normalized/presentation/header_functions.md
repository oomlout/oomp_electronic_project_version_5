# Tapestry · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Audio channels

AIN1/2 and AOUT1/2/3 stereo pairs reach U2 via 1 uF capacitors with ground and 3.3V_A.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 20 | 3.3V_A | C9.1, C14.1, C17.1, C18.1, C19.1, J9.P$1 (1), R18.2, SJ2.1, SJ2.2, U2.18 (AVDD1), U2.37 (AVDD2), U3.2 (OUT) and 1 more in the pin evidence |
| 13 | AIN1L | C25.1 |
| 15 | AIN1R | C26.1 |
| 17 | AIN2L | C37.1 |
| 19 | AIN2R | C38.1 |
| 1 | AOUT1L | C21.2, R8.2 |
| 3 | AOUT1R | C22.2, R9.2 |
| 5 | AOUT2L | C23.2, R10.2 |
| 7 | AOUT2R | C24.2, R11.2 |
| 9 | AOUT3L | C27.2, R12.2 |
| 11 | AOUT3R | C28.2, R13.2 |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |

## JP2 · Control extension

RXD, TXD, MIN and MOUT reach U1. UIA0 to UIA3 and UID0 to UID11 share the row with VIN and 3.3V.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 21 | 3.3V | C7.1, C11.1, C12.1, C13.1, C16.1, C33.1, C43.1, C44.1, C45.1, C46.1, C47.1, C48.1 and 30 more in the pin evidence |
| 23 | 3.3V | C7.1, C11.1, C12.1, C13.1, C16.1, C33.1, C43.1, C44.1, C45.1, C46.1, C47.1, C48.1 and 30 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 75 more in the pin evidence |
| 26 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 75 more in the pin evidence |
| 18 | MIN | U1.75 (PD15) |
| 20 | MOUT | U1.56 (PD16) |
| 17 | RXD | U1.51 (PD28) |
| 19 | TXD | U1.23 (PD30) |
| 1 | UIA0 | U1.17 (PB02) |
| 2 | UIA1 | U1.20 (PB03) |
| 3 | UIA2 | U1.21 (PA21) |
| 4 | UIA3 | U1.16 (PA17) |
| 5 | UID0 | U1.1 (PD00) |
| 6 | UID1 | U1.92 (PD01) |
| 7 | UID2 | U1.91 (PD02) |
| 8 | UID3 | U1.89 (PD03) |
| 9 | UID4 | U1.88 (PD04) |
| 10 | UID5 | U1.87 (PD05) |
| 11 | UID6 | U1.85 (PD06) |
| 12 | UID7 | U1.84 (PD07) |
| 13 | UID8 | U1.80 (PD08) |
| 14 | UID9 | U1.78 (PD09) |
| 15 | UID10 | U1.71 (PD10) |
| 16 | UID11 | U1.69 (PD11) |
| 22 | VIN | J2.PWR, J11.P$1 (1), Q1.3 (D) |
| 24 | VIN | J2.PWR, J11.P$1 (1), Q1.3 (D) |

## J1 · Cortex debug

U1 shares SWCLK/TCK and SWDIO/TMS. TDI, TDO and NRESET are also wired.

[Highlight B75](functional_blocks.html#B75) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C7.1, C11.1, C12.1, C13.1, C16.1, C33.1, C43.1, C44.1, C45.1, C46.1, C47.1, C48.1 and 31 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 74 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 74 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 74 more in the pin evidence |
| 10 | NRESET | C30.1, R24.1, R27.2, R28.1, U1.58 (NRST) |
| 4 | SWCLK/TCK | R23.1, U1.63 (PB07) |
| 2 | SWDIO/TMS | R22.1, U1.57 (PB06) |
| 8 | TDI | U1.74 (PB04) |
| 6 | TDO | U1.77 (PB05) |
| 7 | unconnected-(J1-KEY-Pad7) | — |

## TP2 · Codec test row

BCLK, LRCK, MCLK, TDMI, TDMO and APDN reach U1 and U2 with a ground return.

[Highlight B90](functional_blocks.html#B90) · Physical role `test/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | APDN | U1.70 (PA01), U2.8 (PDN) |
| 3 | BCLK | U1.11 (PB01), U2.48 (BICK) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 76 more in the pin evidence |
| 4 | LRCK | U1.12 (PB00), U2.1 (LRCLK) |
| 2 | MCLK | U1.15 (PA18), U2.47 (MCLK) |
| 6 | TDMI | U1.46 (PA10), U2.42 (STDO1) |
| 5 | TDMO | U1.36 (PD26), U2.7 (STDI1) |

## TP3 · SD test row

SDCLK, SDCMD and SDD0 join U1 and JP5. This row exposes one data line and ground.

[Highlight B91](functional_blocks.html#B91) · Physical role `test/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 76 more in the pin evidence |
| 4 | SDCLK | JP5.CLK, U1.40 (PA25) |
| 3 | SDCMD | JP5.CMD, R5.1, U1.79 (PA28) |
| 2 | SDD0 | JP5.DAT0, R3.1, U1.82 (PA30) |

## TP1 · Trigger test

DBUG reaches U1 and the second contact is ground. Trigger is the source value.

[Highlight B92](functional_blocks.html#B92) · Physical role `test/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DBUG | U1.72 (PA00) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 76 more in the pin evidence |
