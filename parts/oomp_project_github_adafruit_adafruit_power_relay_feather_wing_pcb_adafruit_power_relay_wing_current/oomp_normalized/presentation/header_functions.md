# Adafruit Power Relay Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Relay control

R1 feeds Q1 base from this contact. R2 returns it to GND.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RELAYSIGNAL | R1.1, SJ2.1, SJ3.1, SJ4.1, SJ7.1, SJ8.1, SJ9.1, SJ16.2, SJ17.2, SJ18.2, SJ19.2, SJ20.2 |

## MS2 · Feather host

Relay control can use selectable GPIO, SCK or MOSI links. SW1 reaches reset.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | D1.C, R3.2, U$1.2 (1) |
| 4 | GND | Q1.2 (E), R2.1, SW1.A (P), SW1.A' (P1) |
| 21 | N$21 | SJ16.1 |
| 22 | N$20 | SJ17.1 |
| 23 | N$19 | SJ19.1 |
| 24 | N$17 | SJ18.1 |
| 25 | N$16 | SJ20.1 |
| 5 | N$15 | SJ2.2 |
| 6 | N$14 | SJ3.2 |
| 7 | N$13 | SJ4.2 |
| 10 | N$10 | SJ7.2 |
| 12 | N$8 | SJ9.2 |
| 11 | N$9 | SJ8.2 |
| 1 | N$18 | SW1.B (S), SW1.B' (S1) |
| 26 | USB | — |
| 28 | VBAT | — |
| 3 | unconnected-(MS2-AREF-Pad3) | — |
| 27 | unconnected-(MS2-EN-Pad27) | — |
| 19 | unconnected-(MS2-GPIO5-Pad19) | — |
| 20 | unconnected-(MS2-GPIO6-Pad20) | — |
| 8 | N$12 | — |
| 9 | N$11 | — |
| 13 | N$7 | — |
| 14 | unconnected-(MS2-GPIORX-Pad14) | — |
| 18 | unconnected-(MS2-GPIOSCL-Pad18) | — |
| 17 | unconnected-(MS2-GPIOSDA-Pad17) | — |
| 15 | unconnected-(MS2-GPIOTX-Pad15) | — |
| 16 | unconnected-(MS2-NC-Pad16) | — |
