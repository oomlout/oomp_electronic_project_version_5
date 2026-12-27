# mp3 trigger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Serial triggers

TX and RX-I reach U1 with R20 on RX. USBVCC goes to S2. Check SJ1 and switch position.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP5.1, JP9.2, LED1.C, R17.1, S1.C and 54 more in the pin evidence |
| 1 | NC1 | — |
| 5 | NC2 | — |
| 3 | RX-I | R20.1 |
| 2 | TX | U1.12 (P1_3) |
| 4 | USBVCC | S2.5 |

## JP9 · ISSP access

XRES, TRIG17 and TRIG18 meet U1 for labelled ISSP access with VBUS and ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, LED1.C, R17.1, S1.C and 54 more in the pin evidence |
| 5 | TRIG17 | R37.1, U1.15 (P1_0) |
| 4 | TRIG18 | R38.1, U1.13 (P1_1) |
| 1 | VBUS | F1.1, JP5.2, S2.1, SJ1.3 |
| 3 | XRES | U1.19 (XRES) |

## U10 · Trigger inputs

T1-16 reach U3 through 100 ohm legs. T17/18 reach U1 and JP9 via R37/38.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 18 | T1 | R36.2 |
| 17 | T2 | R35.2 |
| 16 | T3 | R21.2 |
| 15 | T4 | R22.2 |
| 14 | T5 | R23.2 |
| 13 | T6 | R24.2 |
| 12 | T7 | R25.2 |
| 11 | T8 | R26.2 |
| 10 | T9 | R27.2 |
| 9 | T10 | R28.2 |
| 8 | T11 | R29.2 |
| 7 | T12 | R30.2 |
| 6 | T13 | R31.2 |
| 5 | T14 | R32.2 |
| 4 | T15 | R33.2 |
| 3 | T16 | R34.2 |
| 2 | T17 | R37.2 |
| 1 | T18 | R38.2 |

## U9 · Trigger returns

All 18 positions share ground for the U10 trigger bank.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 10 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 17 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP5.1, JP9.2, LED1.C, R17.1 and 37 more in the pin evidence |

## JP5 · VBUS test

VBUS and ground expose the S2 rail before F1.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.C (-), C4.2, C5.C (-), J1.GND (GNDBREAK), J1.P$4 (GND), JP3.6, JP9.2, LED1.C, R17.1, S1.C and 54 more in the pin evidence |
| 2 | VBUS | F1.1, JP9.1, S2.1, SJ1.3 |
