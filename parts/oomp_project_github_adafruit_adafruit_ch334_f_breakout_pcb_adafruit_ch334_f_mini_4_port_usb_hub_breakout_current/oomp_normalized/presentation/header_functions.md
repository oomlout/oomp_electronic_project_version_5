# Adafruit CH334 F Mini 4 Port USB Hub Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB data

Access the USB data pair · Exposes D+2, D-2, GND, VBUS · connects to X2 CH334F

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+2 | X2.10 (D+2) |
| 3 | D-2 | X2.9 (D-2) |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, JP2.4, JP3.4, JP4.4, JP5.4, R1.2 and 4 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C5.1, C6.1, JP2.1, JP3.1, JP4.1, JP5.1, PTC2.1 |

## JP2 · USB data

Access the USB data pair · Exposes D+1, D-1, GND, VBUS · connects to X2 CH334F

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+1 | X2.12 (D+1) |
| 3 | D-1 | X2.11 (D-1) |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, JP1.4, JP3.4, JP4.4, JP5.4, R1.2 and 4 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C5.1, C6.1, JP1.1, JP3.1, JP4.1, JP5.1, PTC2.1 |

## JP3 · USB data

Access the USB data pair · Exposes D+3, D-3, GND, VBUS · connects to X2 CH334F

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+3 | X2.8 (D+3) |
| 3 | D-3 | X2.7 (D-3) |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, JP1.4, JP2.4, JP4.4, JP5.4, R1.2 and 4 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C5.1, C6.1, JP1.1, JP2.1, JP4.1, JP5.1, PTC2.1 |

## JP4 · USB data

Access the USB data pair · Exposes D+4, D-4, GND, VBUS · connects to X2 CH334F

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+4 | X2.6 (D+4) |
| 3 | D-4 | X2.5 (D-4) |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, JP1.4, JP2.4, JP3.4, JP5.4, R1.2 and 4 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C5.1, C6.1, JP1.1, JP2.1, JP3.1, JP5.1, PTC2.1 |

## JP5 · USB common data pair

DPH and DMH carry the USB data pair shared with the USB connector alongside VBUS and GND.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DMH | X1.A7 (D-), X1.B7 (D-), X2.14 (D-U) |
| 2 | DPH | X1.A6 (D+), X1.B6 (D+), X2.15 (D+U) |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, JP1.4, JP2.4, JP3.4, JP4.4, R1.2 and 4 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C5.1, C6.1, JP1.1, JP2.1, JP3.1, JP4.1, PTC2.1 |
