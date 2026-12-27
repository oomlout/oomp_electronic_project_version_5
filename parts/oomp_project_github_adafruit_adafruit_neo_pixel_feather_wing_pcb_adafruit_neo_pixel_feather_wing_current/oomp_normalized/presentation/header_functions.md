# Adafruit Neo Pixel Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather pixel control

Check SJ1 to SJ20 for the selected input. IC2 buffers the first pixel.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | — | — |
| 20 | D6 | SJ20.1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC2.1 (OE), IC2.3 (GND), LED1.4 (GND), LED2.4 (GND), LED3.4 (GND), LED4.4 (GND), LED5.4 (GND) and 29 more in the pin evidence |
| 19 | N$23 | SJ14.1 |
| 21 | N$21 | SJ15.1 |
| 22 | N$20 | SJ16.1 |
| 23 | N$19 | SJ18.1 |
| 24 | N$5 | SJ17.1 |
| 25 | N$3 | SJ19.1 |
| 5 | N$15 | SJ1.2 |
| 6 | N$14 | SJ2.2 |
| 7 | N$13 | SJ3.2 |
| 8 | N$12 | SJ4.2 |
| 9 | N$11 | SJ5.2 |
| 10 | N$10 | SJ6.2 |
| 13 | N$7 | SJ9.2 |
| 12 | N$8 | SJ8.2 |
| 14 | N$6 | SJ10.2 |
| 11 | N$9 | SJ7.2 |
| 18 | N$24 | SJ13.1 |
| 17 | N$25 | SJ12.1 |
| 15 | N$4 | SJ11.2 |
| 1 | N$18 | SW1.B (S), SW1.B' (S1) |
| 26 | USB | D1.A |
| 28 | VBAT | D2.A |
| 3 | unconnected-(MS1-AREF-Pad3) | — |
| 27 | unconnected-(MS1-EN-Pad27) | — |
| 16 | unconnected-(MS1-NC-Pad16) | — |

## JP1 · Pixel data input

DIN reaches IC2 and the input selection links.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIN | IC2.2 (I), SJ1.1, SJ2.1, SJ3.1, SJ4.1, SJ5.1, SJ6.1, SJ7.1, SJ8.1, SJ9.1, SJ10.1, SJ11.1 and 9 more in the pin evidence |

## JP3 · Pixel data output

LED32 DO ends the chain.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$52 | LED32.3 (DO) |
