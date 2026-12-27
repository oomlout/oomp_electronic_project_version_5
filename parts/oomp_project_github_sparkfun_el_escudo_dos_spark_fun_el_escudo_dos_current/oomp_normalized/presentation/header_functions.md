# Spark Fun EL Escudo Dos · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · EL channel A

The pair repeats CHAN_A0 between U2 T1 and HVGND.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP2.1, JP3.1, JP4.1, JP5.1 and 5 more in the pin evidence |
| 2 | Net-(U2-T1) | CHAN_A0.2, R3.2, U2.1 (T1) |

## JP12 · Inverter supply

INV and logic ground repeat JP11. SJ1 provides a link to RAW.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.C (-), D1.C, JP11.1, R2.1, R5.1, R8.1, R11.1, R14.1, R17.1, R20.1, R23.1 and 5 more in the pin evidence |
| 1 | INV | C2.A (+), JP11.2, R27.2, R29.P$2 (2), SJ1.2, U17.4 (OUT) |

## JP13 · Inverter HV contacts

HV and HVGND repeat JP14 on the switched load side.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HV | JP14.2, U2.4 (T2), U4.4 (T2), U6.4 (T2), U8.4 (T2), U10.4 (T2), U12.4 (T2), U14.4 (T2), U16.4 (T2) |
| 2 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP3.1, JP4.1 and 5 more in the pin evidence |

## JP2 · EL channel B

The pair repeats CHAN_B0 between U4 T1 and HVGND.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP3.1, JP4.1, JP5.1 and 5 more in the pin evidence |
| 2 | Net-(U4-T1) | CHAN_B0.2, R6.2, U4.1 (T1) |

## JP3 · EL channel C

The pair repeats CHAN_C0 between U6 T1 and HVGND.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP4.1, JP5.1 and 5 more in the pin evidence |
| 2 | Net-(U6-T1) | CHAN_C0.2, R9.2, U6.1 (T1) |

## JP4 · EL channel D

The pair repeats CHAN_D0 between U8 T1 and HVGND.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP3.1, JP5.1 and 5 more in the pin evidence |
| 2 | Net-(U8-T1) | CHAN_D0.2, R12.2, U8.1 (T1) |

## JP5 · EL channel E

The pair repeats CHAN_E0 between U10 T1 and HVGND.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP3.1, JP4.1 and 5 more in the pin evidence |
| 2 | Net-(U10-T1) | CHAN_E0.2, R15.2, U10.1 (T1) |

## JP6 · EL channel F

The pair repeats CHAN_F0 between U12 T1 and HVGND.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP3.1, JP4.1 and 5 more in the pin evidence |
| 2 | Net-(U12-T1) | CHAN_F0.2, R18.2, U12.1 (T1) |

## JP7 · EL channel G

The pair repeats CHAN_G0 between U14 T1 and HVGND.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP3.1, JP4.1 and 5 more in the pin evidence |
| 2 | Net-(U14-T1) | CHAN_G0.2, R21.2, U14.1 (T1) |

## JP8 · EL channel H

The pair repeats CHAN_H0 between U16 T1 and HVGND.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HVGND | CHAN_A0.1, CHAN_B0.1, CHAN_C0.1, CHAN_D0.1, CHAN_E0.1, CHAN_F0.1, CHAN_G0.1, CHAN_H0.1, JP1.1, JP2.1, JP3.1, JP4.1 and 5 more in the pin evidence |
| 2 | Net-(U16-T1) | CHAN_H0.2, R24.2, U16.1 (T1) |

## JP10 · EL channel controls

EL_A through EL_H reach eight separate optocoupler inputs from the Arduino shield.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EL_A | U1.1 (A), U18.D2 |
| 2 | EL_B | U3.1 (A), U18.D3 (*D3) |
| 3 | EL_C | U5.1 (A), U18.D4 |
| 4 | EL_D | U7.1 (A), U18.D5 (*D5) |
| 5 | EL_E | U9.1 (A), U18.D6 (*D6) |
| 6 | EL_F | U11.1 (A), U18.D7 |
| 7 | EL_G | U13.1 (A), U18.D8 |
| 8 | EL_H | U15.1 (A), U18.D9 (*D9) |
