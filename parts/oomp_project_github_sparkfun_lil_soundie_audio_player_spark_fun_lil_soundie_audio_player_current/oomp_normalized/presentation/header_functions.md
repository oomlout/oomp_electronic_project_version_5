# Spark Fun Lil Soundie Audio Player · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm flash capacity and fitted device for U3. The 4MB value and AT25SF041 symbol are ambiguous.

## J4 · Playback control

RX, TX and PWRBTN reach U2. L_AC and R_AC share the coupled jack signals.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.1, C2.1, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 29 more in the pin evidence |
| 5 | L_AC | C13.2, J1.TIP (LEFT), R5.2 |
| 1 | PWRBTN | R17.2, S1.3 (2), U2.37 (POWBTN) |
| 2 | RX | U2.27 (RX/GPIO1_4) |
| 6 | R_AC | C14.2, J1.RING (RIGHT), R4.2 |
| 3 | TX | U2.26 (TX/GPIO1_5) |

## J3 · Playback inputs

IO_00 through IO_05 reach U2 with R19 to R24 pulling down. VCC feeds D1.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.1, C2.1, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 29 more in the pin evidence |
| 3 | IO_00 | R19.1, U2.2 (NFDIO0/IO0_0) |
| 4 | IO_01 | R20.1, U2.3 (NFDIO1/IO0_1) |
| 5 | IO_02 | R21.1, U2.4 (NFDIO2/IO0_2) |
| 6 | IO_03 | R22.1, U2.5 (NFDIO3/IO0_3) |
| 7 | IO_04 | R23.1, U2.9 (NFDIO4/IO0_4) |
| 8 | IO_05 | R24.1, U2.10 (NFDIO5/IO0_5) |
| 1 | VCC | D1.A |
