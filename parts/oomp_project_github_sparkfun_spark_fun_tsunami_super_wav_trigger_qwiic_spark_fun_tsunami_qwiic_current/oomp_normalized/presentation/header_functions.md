# Spark Fun Tsunami Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U3 population. The source lists ATSAMS70N19A-AN and ATSAMS70N20A-AN for different voice counts.

## J7 · Digital supply

3.3V reaches U3 and the card circuitry.

[Highlight B130](functional_blocks.html#B130) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C8.1, C10.1, C11.1, C12.1, C13.1, C15.1, C16.1, C27.1, C28.1, D4.4 (A), FB3.1 and 32 more in the pin evidence |

## J6 · Analog supply

VCCA reaches the analog codec rail. Verify the regulator before attaching a load.

[Highlight B131](functional_blocks.html#B131) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCCA | C5.1, R11.2, U5.2 (OUT), U5.4 (OUT), C29.1, C30.1, C31.1, C32.1, C35.2, C37.1, C38.1, C57.1 and 9 more in the pin evidence |

## J17 · Analog return

AGND joins J14 and the codec. FB4 separates DGND.

[Highlight B132](functional_blocks.html#B132) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 36 more in the pin evidence |

## J13 · Codec expansion

U7 shares SPI0, APDN, TDMI, TDMO, BCLK and LRCK with U3 and this row.

[Highlight B133](functional_blocks.html#B133) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | APDN | U3.70 (PA01), U7.10 (~{PD/RST}) |
| 6 | BCLK | U3.11 (PB01), U7.17 (DBCLK), U7.21 (ABCLK) |
| 10 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 69 more in the pin evidence |
| 5 | LRCK | U3.12 (PB00), U7.18 (DLRCLK), U7.22 (ALRCLK) |
| 3 | SPI0_CIPO | U3.45 (PD20), U7.24 (COUT/SDA) |
| 4 | SPI0_COPI | U3.43 (PD21), U7.23 (CIN/ADR0) |
| 2 | SPI0_NPCS1 | R4.1, U3.35 (PD25), U7.27 (~{CLATCH}/ADR1) |
| 1 | SPI0_SPCK | U3.41 (PD22), U7.26 (CCLK/SCL) |
| 7 | TDMI | U3.46 (PA10), U7.20 (ASDATA1) |
| 8 | TDMO | U3.36 (PD26), U7.16 (DSDATA1) |

## J3 · Debug signal

DBUG reaches U3. This single contact omits the other debug lines.

[Highlight B134](functional_blocks.html#B134) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DBUG | U3.72 (PA00) |

## J2 · Power return

Both contacts provide the input return for J1.

[Highlight B135](functional_blocks.html#B135) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 68 more in the pin evidence |
| 2 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 68 more in the pin evidence |

## J15 · MIDI ports

Input pins 4 and 5 serve the U6 optocoupler circuit. The output pair uses the buffered MOUT path.

[Highlight B136](functional_blocks.html#B136) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 69 more in the pin evidence |
| 1 | MIDI-IN-PIN4 | R45.1 |
| 2 | MIDI-IN-PIN5 | D3.A, U6.3 (C) |
| 3 | MIDI-OUT-PIN4 | R47.1 |
| 5 | MIDI-OUT-PIN5 | R46.2 |

## J8 · Playing status

The PLAYING contact reaches U3 PA16. Check firmware state.

[Highlight B137](functional_blocks.html#B137) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$8 | U3.30 (PA16) |

## J1 · Input power

Both VIN pins reach Q1 ahead of REGINPUTS. Confirm supply polarity at J2.

[Highlight B138](functional_blocks.html#B138) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | Q1.3 (D) |
| 2 | VIN | Q1.3 (D) |

## J14 · Analog audio

AIN1L and AIN1R accompany four stereo output pairs. Check C39 to C46 coupling and AGND.

[Highlight B139](functional_blocks.html#B139) · Physical role `connector/header/audio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 12 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 14 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 16 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 18 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 2 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 20 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 4 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 6 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 8 | AGND | C3.2, C5.2, R7.1, C29.2, C30.2, C31.2, C32.2, C37.2, C38.2, C47.2, C48.2, C49.2 and 27 more in the pin evidence |
| 17 | AIN1L | C63.2 |
| 19 | AIN1R | C66.2 |
| 5 | AOUT2L | C44.2 |
| 9 | AOUT3L | C42.2 |
| 15 | N$18 | C39.2 |
| 13 | N$19 | C40.2 |
| 11 | N$20 | C41.2 |
| 7 | N$22 | C43.2 |
| 3 | N$33 | C45.2 |
| 1 | N$32 | C46.2 |

## J11 · Digital triggers

UID1 to UID8 join U3 with separate return contacts.

[Highlight B140](functional_blocks.html#B140) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 12 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 14 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 16 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 2 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 4 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 6 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 8 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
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

[Highlight B141](functional_blocks.html#B141) · Physical role `connector/header/gpio`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 12 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 14 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 16 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 2 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 4 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 6 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 8 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 62 more in the pin evidence |
| 7 | UIA1 | U3.17 (PB02) |
| 5 | UIA2 | U3.20 (PB03) |
| 3 | UIA3 | U3.21 (PA21) |
| 1 | UIA4 | U3.16 (PA17) |
| 15 | UID9 | U3.89 (PD03) |
| 13 | UID10 | U3.91 (PD02) |
| 11 | UID11 | U3.92 (PD01) |
| 9 | UID12 | U3.1 (PD00) |

## J9 · Controller debug

SWCLK/TCK, SWDIO/TMS, TDI, TDO and NRESET reach U3 with 3.3V and return.

[Highlight B142](functional_blocks.html#B142) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C8.1, C10.1, C11.1, C12.1, C13.1, C15.1, C16.1, C27.1, C28.1, D4.4 (A), FB3.1 and 32 more in the pin evidence |
| 3 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 67 more in the pin evidence |
| 5 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 67 more in the pin evidence |
| 9 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 67 more in the pin evidence |
| 10 | NRESET | C1.1, R1.2, R3.1, R10.1, TP9.1, U3.58 (NRST) |
| 4 | SWCLK/TCK | R9.1, TP6.1, U3.63 (PB07) |
| 2 | SWDIO/TMS | R6.1, TP5.1, U3.57 (PB06) |
| 8 | TDI | TP8.1, U3.74 (PB04) |
| 6 | TDO | TP7.1, U3.77 (PB05) |
| 7 | unconnected-(J9-KEY-Pad7) | — |

## J18 · Serial target

RXD and TXD reach U3 with the digital return. Check unassigned contacts.

[Highlight B143](functional_blocks.html#B143) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | DGND | C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 69 more in the pin evidence |
| 3 | RXD | U3.51 (PD28) |
| 2 | TXD | U3.23 (PD30) |
| 5 | unconnected-(J18-CTS-Pad5) | — |
| 1 | unconnected-(J18-DTR-Pad1) | — |
| 4 | unconnected-(J18-VCC-Pad4) | — |
