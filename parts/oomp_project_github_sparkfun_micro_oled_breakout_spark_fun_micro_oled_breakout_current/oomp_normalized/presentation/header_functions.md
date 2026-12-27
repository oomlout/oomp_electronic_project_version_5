# Spark Fun Micro OLED Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Selectable OLED bus

D0/SCK, D1/MOSI and D2 support serial or parallel modes with CS, RESET and D/C. Check SJ1, SJ2 and SJ5 for I²C.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | CS | OLED1.11 (~{CS}) |
| 6 | D/C | OLED1.13 (D/~{C}), SJ4.2 |
| 4 | D0/SCK | OLED1.16 (D0/SCK) |
| 3 | D1/MOSI | OLED1.17 (D1/MOSI), SJ5.1 |
| 5 | D2 | OLED1.18 (D2), SJ5.2 |
| 1 | GND | C1.2, C4.2, C5.2, C6.2, OLED1.1 (GND), OLED1.27 (VLSS), OLED1.28 (GND), OLED1.7 (VSS), R1.1, SJ1.3, SJ2.3, SJ4.3 |
| 7 | RESET | OLED1.12 (~{RESET}) |
| 2 | VDD | C4.1, OLED1.8 (VDD), R2.2, SJ3.2 |

## JP2 · OLED parallel extension

D3 to D7, RD/E and WR/RW complement JP1 in parallel mode. SJ3 can join VBAT to VDD.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D3 | OLED1.19 (D3) |
| 5 | D4 | OLED1.20 (D4) |
| 6 | D5 | OLED1.21 (D5) |
| 7 | D6 | OLED1.22 (D6) |
| 8 | D7 | OLED1.23 (D7) |
| 3 | RD/E | OLED1.15 (E/~{RD}) |
| 1 | VBAT | C6.1, OLED1.6 (VBAT), SJ3.1 |
| 2 | WR/RW | OLED1.14 (R/~{W}) |
