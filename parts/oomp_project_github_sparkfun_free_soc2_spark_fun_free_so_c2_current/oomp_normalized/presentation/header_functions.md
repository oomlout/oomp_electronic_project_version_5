# Spark Fun Free So C2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP7 · Arduino upper I/O

D8 to D13 reach U1. D11 to D13 share JP13. A4 and A5 repeat JP4.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | A4 | JP4.5, U1.90 (P6[1]), SJ7.1 |
| 10 | A5 | JP4.6, U1.89 (P6[0]), SJ6.1 |
| 1 | D8 | U1.4 (P12[4]) |
| 2 | D9 | U1.5 (P12[5]) |
| 3 | D10 | U1.6 (P6[4]) |
| 4 | D11 | JP13.4, U1.7 (P6[5]) |
| 5 | D12 | JP13.1, U1.8 (P6[6]) |
| 6 | D13 | JP13.3, R21.1, U1.9 (P6[7]) |
| 7 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1 and 79 more in the pin evidence |
| 8 | unconnected-(JP7-Pad8) | — |

## JP4 · Arduino analog

A0 through A5 reach U1. A4 and A5 are repeated at JP7.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U1.94 (P15[5]) |
| 2 | A1 | U1.93 (P15[4]) |
| 3 | A2 | U1.92 (P6[3]) |
| 4 | A3 | U1.91 (P6[2]) |
| 5 | A4 | JP7.9, U1.90 (P6[1]), SJ7.1 |
| 6 | A5 | JP7.10, U1.89 (P6[0]), SJ6.1 |

## JP5 · Arduino digital

D0 through D7 reach U1. Confirm programmable pin functions.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | U1.95 (P2[0]), R10.2 |
| 2 | D1 | U1.96 (P2[1]), R9.2 |
| 3 | D2 | U1.97 (P2[2]) |
| 4 | D3 | U1.98 (P2[3]) |
| 5 | D4 | U1.99 (P2[4]) |
| 6 | D5 | U1.1 (P2[5]) |
| 7 | D6 | U1.2 (P2[6]) |
| 8 | D7 | U1.3 (P2[7]) |

## JP6 · Arduino power

Reset joins U1. Verify VDDIO_ARDUINO, V_IN, 5V and 3.3V separately.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | U1.37 (VDDD0), U1.88 (VDDD1), C2.1, C3.1, C4.1, R1.2, R11.2, S3.3 (S), S4.3 (S), U3.5 (OUT), C19.1, C21.1 and 4 more in the pin evidence |
| 4 | 5V | U1.65 (VDDA), C5.1, C6.1, R12.2, S3.1 (O), S4.1 (O), U2.5 (OUT), C20.1, C23.1, U7.44 (VDDA) |
| 2 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11 and 78 more in the pin evidence |
| 3 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12, JP10.1, JP11.11 and 78 more in the pin evidence |
| 7 | VDDIO_ARDUINO | JP13.2, U1.100 (VDDIO2), C11.1, S3.2 (P) |
| 1 | V_IN | C37.1, C38.1, D4.C, SJ1.2, SJ2.2, U2.1 (IN), U2.3 (EN), U3.1 (IN), U3.3 (EN) |
| 8 | unconnected-(JP6-Pad8) | — |
| 6 | !RESET | JP13.5, JP17.10, U1.15 (~{XRES}), R1.1, S2.1, U7.3 (P12[4]) |

## JP10 · PSoC port 12

P12.0 to P12.3, P12.6 and P12.7 reach U1 alongside VDDIO and ground.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 79 more in the pin evidence |
| 3 | P12.0 | U1.53 (P12[0]) |
| 4 | P12.1 | U1.54 (P12[1]) |
| 5 | P12.2 | U1.67 (P12[2]) |
| 6 | P12.3 | U1.68 (P12[3]) |
| 7 | P12.6 | U1.29 (P12[6]) |
| 8 | P12.7 | U1.30 (P12[7]) |
| 2 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0) and 16 more in the pin evidence |

## JP13 · Arduino six-pin

D11, D12 and D13 join JP7 beside reset, VDDIO_ARDUINO and ground. Verify SPI configuration.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D11 | JP7.4, U1.7 (P6[5]) |
| 1 | D12 | JP7.5, U1.8 (P6[6]) |
| 3 | D13 | JP7.6, R21.1, U1.9 (P6[7]) |
| 6 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 79 more in the pin evidence |
| 2 | VDDIO_ARDUINO | JP6.7, U1.100 (VDDIO2), C11.1, S3.2 (P) |
| 5 | !RESET | JP6.6, JP17.10, U1.15 (~{XRES}), R1.1, S2.1, U7.3 (P12[4]) |

## JP11 · PSoC port 5

P5.0 through P5.7 reach U1 alongside VDDIO and ground.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 78 more in the pin evidence |
| 12 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 78 more in the pin evidence |
| 2 | P5.0 | U1.16 (P5[0]) |
| 1 | P5.1 | U1.17 (P5[1]) |
| 4 | P5.2 | U1.18 (P5[2]) |
| 3 | P5.3 | U1.19 (P5[3]) |
| 6 | P5.4 | U1.31 (P5[4]) |
| 5 | P5.5 | U1.32 (P5[5]) |
| 8 | P5.6 | U1.33 (P5[6]) |
| 7 | P5.7 | U1.34 (P5[7]) |
| 10 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |
| 9 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |

## JP12 · PSoC port 3

P3.0 through P3.7 reach U1 alongside VDDIO and ground.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 78 more in the pin evidence |
| 12 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 78 more in the pin evidence |
| 1 | P3.0 | U1.44 (P3[0]) |
| 2 | P3.1 | U1.45 (P3[1]) |
| 3 | P3.2 | U1.46 (P3[2]) |
| 4 | P3.3 | U1.47 (P3[3]) |
| 5 | P3.4 | U1.48 (P3[4]) |
| 6 | P3.5 | U1.49 (P3[5]) |
| 7 | P3.6 | U1.51 (P3[6]) |
| 8 | P3.7 | U1.52 (P3[7]) |
| 10 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |
| 9 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |

## JP15 · Debugger I/O

Debug P12.6 RX and P12.7 TX accompany P0, P1 and P3 I/O from U7. Verify VDDIO.

[Highlight B65](functional_blocks.html#B65) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DEBUG_P0.0 | U7.48 (P0[0]) |
| 4 | DEBUG_P0.1 | U7.49 (P0[1]) |
| 2 | DEBUG_P1.2 | U7.13 (P1[2]) |
| 12 | DEBUG_P3.0 | U7.29 (P3[0]) |
| 5 | DEBUG_P3.4 | U7.33 (P3[4]) |
| 6 | DEBUG_P3.5 | U7.34 (P3[5]) |
| 7 | DEBUG_P3.6 | U7.36 (P3[6]) |
| 8 | DEBUG_P3.7 | U7.37 (P3[7]) |
| 9 | DEBUG_P12.6_RX | R9.1, U7.20 (P12[6]) |
| 10 | DEBUG_P12.7_TX | R10.1, U7.21 (P12[7]) |
| 11 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 79 more in the pin evidence |
| 1 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3) and 16 more in the pin evidence |

## JP8 · PSoC port 0

P0.0 through P0.7 reach U1 alongside VDDIO and ground.

[Highlight B66](functional_blocks.html#B66) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP9.11, JP9.12, JP10.1, JP11.11 and 78 more in the pin evidence |
| 12 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP9.11, JP9.12, JP10.1, JP11.11 and 78 more in the pin evidence |
| 1 | P0.0 | U1.71 (P0[0]) |
| 2 | P0.1 | U1.72 (P0[1]) |
| 3 | P0.2 | U1.73 (P0[2]), SJ3.1 |
| 4 | P0.3 | U1.74 (P0[3]), SJ4.1 |
| 5 | P0.4 | U1.76 (P0[4]), SJ5.1 |
| 6 | P0.5 | U1.77 (P0[5]) |
| 7 | P0.6 | U1.78 (P0[6]) |
| 8 | P0.7 | U1.79 (P0[7]) |
| 10 | VDDIO | JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |
| 9 | VDDIO | JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |

## JP9 · PSoC port 4

P4.0 through P4.7 reach U1 alongside VDDIO and ground.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP10.1, JP11.11 and 78 more in the pin evidence |
| 12 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP10.1, JP11.11 and 78 more in the pin evidence |
| 2 | P4.0 | U1.69 (P4[0]) |
| 1 | P4.1 | U1.70 (P4[1]) |
| 4 | P4.2 | U1.80 (P4[2]) |
| 3 | P4.3 | U1.81 (P4[3]) |
| 6 | P4.4 | U1.82 (P4[4]) |
| 5 | P4.5 | U1.83 (P4[5]) |
| 8 | P4.6 | U1.84 (P4[6]) |
| 7 | P4.7 | U1.85 (P4[7]) |
| 10 | VDDIO | JP8.10, JP8.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |
| 9 | VDDIO | JP8.10, JP8.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0), C9.1 and 15 more in the pin evidence |

## JP14 · Debugger access

DEBUG_SWDCK_TCK, DEBUG_SWDIO_TMS, SWV_TDO and TDI reach U7 beside DEBUG_RESET.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | DEBUG_SWDCK_TCK | U7.12 (P1[1]) |
| 2 | DEBUG_SWDIO_TMS | U7.11 (P1[0]) |
| 6 | DEBUG_SWV_TDO | U7.14 (P1[3]) |
| 8 | DEBUG_TDI | U7.15 (P1[4]) |
| 3 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 5 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 7 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 9 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 1 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, JP17.1, U1.26 (VDDIO1), U1.50 (VDDIO3) and 16 more in the pin evidence |
| 10 | !DEBUG_RESET | R2.1, S1.1, U7.10 (~{XRES}) |

## JP17 · SWD debug

DNP target row. P1.0 and P1.1 share U1 and U7. P1.3, P1.4, reset, ground and VDDIO complete the debug pattern.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 5 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 7 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 9 | GND | C12.2, C14.2, C18.2, C24.2, D5.C, JP6.2, JP6.3, JP7.7, JP8.11, JP8.12, JP9.11, JP9.12 and 76 more in the pin evidence |
| 2 | P1.0 | U1.20 (P1[0]), U7.46 (P12[2]) |
| 4 | P1.1 | U1.21 (P1[1]), U7.47 (P12[3]) |
| 6 | P1.3 | U1.23 (P1[3]) |
| 8 | P1.4 | U1.24 (P1[4]) |
| 1 | VDDIO | JP8.10, JP8.9, JP9.10, JP9.9, JP10.2, JP11.10, JP11.9, JP12.10, JP12.9, U1.26 (VDDIO1), U1.50 (VDDIO3), U1.75 (VDDIO0) and 16 more in the pin evidence |
| 10 | !RESET | JP6.6, JP13.5, U1.15 (~{XRES}), R1.1, S2.1, U7.3 (P12[4]) |
