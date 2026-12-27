# 128x64 Mono OLED PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## B1 · OLED mode and data

BS0–2 reach the mode pulls. R/W, E/RD and D7–3 go to the panel. Selection unknown.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BS0 | R1.2, U$1.10 (BS0) |
| 2 | BS1 | R2.2, U$1.11 (BS1) |
| 3 | BS2 | R3.2, U$1.12 (BS2) |
| 10 | D3 | U$1.21 (D3) |
| 9 | D4 | U$1.22 (D4) |
| 8 | D5 | U$1.23 (D5) |
| 7 | D6 | U$1.24 (D6) |
| 6 | D7 | U$1.25 (D7) |
| 5 | E/RD | U$1.17 (E/RD) |
| 4 | R/W | U$1.16 (R/W) |

## P0\0 · OLED data and supplies

D2–0, D/C, /RES and /CS reach the panel with separate VCC, VBAT and VDD contacts.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | /CS | U$1.13 (/CS) |
| 6 | /RES | U$1.14 (/RES) |
| 5 | D/C | U$1.15 (D/C) |
| 4 | D0 | U$1.18 (D0/DI) |
| 3 | D1 | U$1.19 (D1/SCLK) |
| 2 | D2 | U$1.20 (D2) |
| 10 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, R1.1, R2.1, R3.1, R4.1, U$1.1 (MT), U$1.29 (VLSS), U$1.30 (MT2) and 1 more in the pin evidence |
| 8 | VBAT | U$1.6 (VBAT) |
| 1 | VCC | C6.1, C7.1, U$1.28 (VCC) |
| 9 | VDD | C4.1, C5.1, U$1.9 (VDD) |
