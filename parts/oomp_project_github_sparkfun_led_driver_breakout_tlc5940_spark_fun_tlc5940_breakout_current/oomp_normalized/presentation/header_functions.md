# Spark Fun TLC5940 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP22 · Shift data input

SIN reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BLANK | JP23.3, U3.31 (BLANK) |
| 7 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 1 | GSCLK | JP23.1, U3.24 (GSCLK) |
| 5 | SCLK | JP23.5, U3.1 (SCLK) |
| 4 | SIN | U3.2 (SIN) |
| 6 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |
| 2 | XLAT | JP23.2, U3.32 (XLAT) |

## JP19 · Driver mode and fault

VPRG reaches U3 and SJ2. XERR reaches U3 pin 22.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VPRG | JP20.1, SJ2.2, U3.3 (VPRG) |
| 2 | XERR | JP20.2, U3.22 (XERR) |

## JP20 · Driver mode and fault

VPRG reaches U3 and SJ2. XERR reaches U3 pin 22.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VPRG | JP19.1, SJ2.2, U3.3 (VPRG) |
| 2 | XERR | JP19.2, U3.22 (XERR) |

## JP1 · LED channel 0

U3 OUT0 reaches R3 to VCC. Header also carries VCC and GND.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT0 | R3.1, U3.4 (OUT0) |
| 2 | VCC | C2.A (+), JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP10 · LED channel 6

U3 OUT6 reaches R9 to VCC. Header also carries VCC and GND.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT6 | R9.1, U3.10 (OUT6) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP11 · LED channel 10

U3 OUT10 reaches R13 to VCC. Header also carries VCC and GND.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT10 | R13.1, U3.16 (OUT10) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP12.2 and 24 more in the pin evidence |

## JP12 · LED channel 14

U3 OUT14 reaches R17 to VCC. Header also carries VCC and GND.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT14 | R17.1, U3.20 (OUT14) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |

## JP13 · LED channel 3

U3 OUT3 reaches R6 to VCC. Header also carries VCC and GND.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT3 | R6.1, U3.7 (OUT3) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |

## JP14 · LED channel 7

U3 OUT7 reaches R10 to VCC. Header also carries VCC and GND.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT7 | R10.1, U3.11 (OUT7) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |

## JP15 · LED channel 11

U3 OUT11 reaches R14 to VCC. Header also carries VCC and GND.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT11 | R14.1, U3.17 (OUT11) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |

## JP16 · LED channel 15

U3 OUT15 reaches R18 to VCC. Header also carries VCC and GND.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 3 | OUT15 | R18.1, U3.21 (OUT15) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |

## JP2 · LED channel 4

U3 OUT4 reaches R7 to VCC. Header also carries VCC and GND.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT4 | R7.1, U3.8 (OUT4) |
| 2 | VCC | C2.A (+), JP1.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP3 · LED channel 8

U3 OUT8 reaches R11 to VCC. Header also carries VCC and GND.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT8 | R11.1, U3.14 (OUT8) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP4 · LED channel 12

U3 OUT12 reaches R15 to VCC. Header also carries VCC and GND.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT12 | R15.1, U3.18 (OUT12) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP5 · LED channel 1

U3 OUT1 reaches R4 to VCC. Header also carries VCC and GND.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP6.1, JP7.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT1 | R4.1, U3.5 (OUT1) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP6 · LED channel 5

U3 OUT5 reaches R8 to VCC. Header also carries VCC and GND.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP7.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT5 | R8.1, U3.9 (OUT5) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP7 · LED channel 9

U3 OUT9 reaches R12 to VCC. Header also carries VCC and GND.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP8.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT9 | R12.1, U3.15 (OUT9) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP8 · LED channel 13

U3 OUT13 reaches R16 to VCC. Header also carries VCC and GND.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP9.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT13 | R16.1, U3.19 (OUT13) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP9.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP9 · LED channel 2

U3 OUT2 reaches R5 to VCC. Header also carries VCC and GND.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP10.1 and 13 more in the pin evidence |
| 3 | OUT2 | R5.1, U3.6 (OUT2) |
| 2 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP10.2, JP11.2, JP12.2 and 24 more in the pin evidence |

## JP23 · Shift data output

SOUT reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BLANK | JP22.3, U3.31 (BLANK) |
| 7 | GND | C1.C (-), C2.C (-), C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 13 more in the pin evidence |
| 1 | GSCLK | JP22.1, U3.24 (GSCLK) |
| 5 | SCLK | JP22.5, U3.1 (SCLK) |
| 4 | SOUT | U3.23 (SOUT) |
| 6 | VCC | C2.A (+), JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 24 more in the pin evidence |
| 2 | XLAT | JP22.2, U3.32 (XLAT) |
