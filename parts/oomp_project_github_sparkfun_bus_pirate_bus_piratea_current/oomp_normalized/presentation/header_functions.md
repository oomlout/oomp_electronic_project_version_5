# Bus Piratea · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · PIC programming

PGC, PGD and MCLR reach U3 with target VCC and ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C9.2, C10.2, C11.2, J1.GND, JP1.1, LED3.C, LED4.C and 25 more in the pin evidence |
| 1 | PGC | U3.5 (RB1/AN3/RP1/CN5/C2IN+/PGC1/EMUC1) |
| 2 | PGD | U3.4 (RB0/AN2/RP0/CN4/C2IN-/PGD1/EMUD1) |
| 4 | VCC | C1.1, C2.1, C3.1, C10.1, R4.2, R6.2, R10.2, U1.5 (OUT), U3.13 (VDD), U3.28 (VDD), U5.4 (VCCIO) |
| 5 | ~{MCLR} | R10.1, U3.1 (MCLR) |

## JP1 · Probe bus

MOSI, MISO, CLK and CS are shared probe lines. Check ADC, VEXTERN and switched supply selection.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | ADC | R3.6 (2) |
| 6 | AUX1 | U3.21 (PMD2/TDI/EMUD2/PGD2/CN16/RP10/RB10) |
| 7 | CLK | R12.1, U3.17 (PMD4/SCL1/TCK/CN22/RP8/RB8) |
| 9 | CS | R12.3 (1), U3.15 (PMD6/ASCL1/EMUC3/PGC3/CN24/RP6/RB6) |
| 1 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C9.2, C10.2, C11.2, J1.GND, JP2.3, LED3.C, LED4.C and 25 more in the pin evidence |
| 10 | MISO | R12.2 (1), U3.16 (PMD5/INT0/CN23/RP7/RB7) |
| 8 | MOSI | R11.1, U3.18 (PMD3/SDA1/TDO/CN21/RP9/RB9) |
| 2 | SW3V3 | C7.1, R2.6 (2), R9.2, U2.5 (OUT) |
| 3 | SW5V0 | C8.1, R2.8 (2), U4.5 (OUT) |
| 5 | VEXTERN | R3.8 (2), U6.1 (A), U6.11 (A), U6.4 (A), U6.8 (A) |
