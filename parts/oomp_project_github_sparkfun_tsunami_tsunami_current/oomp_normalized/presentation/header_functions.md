# tsunami · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Digital supply

3.3V reaches U3 and the card circuitry.

[Highlight B96](functional_blocks.html#B96) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C8.1, C10.1, C11.1, C12.1, C13.1, C15.1, C16.1, C27.1, C28.1, FB3.1, J5.1 (VCC) and 33 more in the pin evidence |

## J6 · Analog supply

VCCA reaches the analog codec rail. Verify the regulator before attaching a load.

[Highlight B97](functional_blocks.html#B97) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCCA | C5.1, R11.2, U1.2 (OUT), U1.4 (OUT), C31.1, C32.1, C37.1, C38.1, JP1.1, JP1.2, U4.18 (AVDD1), U4.37 (AVDD2) |

## J3 · Debug signal

DBUG reaches U3. This single contact omits the other debug lines.

[Highlight B98](functional_blocks.html#B98) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DBUG | U3.72 (PA00) |

## J13 · Return

GND joins J14 and U3.

[Highlight B99](functional_blocks.html#B99) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 108 more in the pin evidence |

## J2 · Power return

Both contacts provide the input return for J1.

[Highlight B100](functional_blocks.html#B100) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 107 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 107 more in the pin evidence |

## J15 · MIDI ports

Input pins 4 and 5 serve the U6 optocoupler circuit. The output pair uses the buffered MOUT path.

[Highlight B101](functional_blocks.html#B101) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 108 more in the pin evidence |
| 1 | MIDI-IN-PIN4 | R45.1 |
| 2 | MIDI-IN-PIN5 | D3.A, U6.3 (C) |
| 3 | MIDI-OUT-PIN4 | R47.1 |
| 5 | MIDI-OUT-PIN5 | R46.2 |

## J8 · Playing status

The PLAYING contact reaches U3 PA16. Check firmware state.

[Highlight B102](functional_blocks.html#B102) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U3-PA16) | U3.30 (PA16) |

## J1 · Input power

Both VIN pins reach Q1 ahead of REGINPUTS. Confirm supply polarity at J2.

[Highlight B103](functional_blocks.html#B103) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | Q1.3 (D) |
| 2 | VIN | Q1.3 (D) |

## J14 · Analog audio

AIN1L and AIN1R accompany AOUT1 to AOUT4 stereo pairs. Check U4 coupling and ground.

[Highlight B104](functional_blocks.html#B104) · Physical role `connector/header/audio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | AIN1L | C29.1 |
| 19 | AIN1R | C30.1 |
| 1 | AOUT1L | C47.1, R37.2 |
| 3 | AOUT1R | C48.1, R38.2 |
| 5 | AOUT2L | C49.1, R39.2 |
| 7 | AOUT2R | C50.1, R40.2 |
| 9 | AOUT3L | C51.1, R41.2 |
| 11 | AOUT3R | C52.1, R42.2 |
| 13 | AOUT4L | C53.1, R43.2 |
| 15 | AOUT4R | C54.1, R44.2 |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 99 more in the pin evidence |

## J11 · Digital triggers

UID1 to UID8 join U3 with separate return contacts.

[Highlight B105](functional_blocks.html#B105) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 15 | UID1 | U3.65 (PD12) |
| 13 | UID2 | U3.69 (PD11) |
| 11 | UID3 | U3.78 (PD09) |
| 9 | UID4 | U3.80 (PD08) |
| 7 | UID5 | U3.84 (PD07) |
| 5 | UID6 | U3.85 (PD06) |
| 3 | UID7 | U3.87 (PD05) |
| 1 | UID8 | U3.88 (PD04) |

## J10 · Mixed triggers

UIA1 to UIA4 and UID9 to UID12 join U3 beside the return contacts.

[Highlight B106](functional_blocks.html#B106) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 101 more in the pin evidence |
| 7 | UIA1 | U3.17 (PB02) |
| 5 | UIA2 | U3.20 (PB03) |
| 3 | UIA3 | U3.21 (PA21) |
| 1 | UIA4 | U3.16 (PA17) |
| 15 | UID9 | U3.89 (PD03) |
| 13 | UID10 | U3.91 (PD02) |
| 11 | UID11 | U3.92 (PD01) |
| 9 | UID12 | U3.1 (PD00) |

## J5 · Controller debug

SWCLK/TCK, SWDIO/TMS, TDI, TDO and NRESET reach U3 with 3.3V and return.

[Highlight B107](functional_blocks.html#B107) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C8.1, C10.1, C11.1, C12.1, C13.1, C15.1, C16.1, C27.1, C28.1, FB3.1, J7.1 and 33 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 106 more in the pin evidence |
| 10 | NRESET | C1.1, R1.2, R3.1, R10.1, TP9.P$1 (1), U3.58 (NRST) |
| 4 | SWCLK/TCK | R9.1, TP6.P$1 (1), U3.63 (PB07) |
| 2 | SWDIO/TMS | R6.1, TP5.P$1 (1), U3.57 (PB06) |
| 8 | TDI | TP8.P$1 (1), U3.74 (PB04) |
| 6 | TDO | TP7.P$1 (1), U3.77 (PB05) |
| 7 | unconnected-(J5-KEY-Pad7) | — |

## J9 · Serial target

RXD and TXD reach U3 with the digital return. Check unassigned contacts.

[Highlight B108](functional_blocks.html#B108) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 108 more in the pin evidence |
| P$3 | RXD | U3.51 (PD28) |
| P$2 | TXD | U3.23 (PD30) |
| P$5 | unconnected-(J9-CTS-PadP$5) | — |
| P$1 | unconnected-(J9-DTR-PadP$1) | — |
| P$4 | unconnected-(J9-VCC-PadP$4) | — |
