# Adafruit TS3 USB30 USB 1 to 2 Switch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Control and status

Use the control or status pins · Exposes ~{OE} · connects to U1 TS3USB30RSWR

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{OE} | R4.2, U1.8 (~{OE}) |

## JP4 · USB channel selection

S reaches U1 select to control which USB pair is connected.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | S | R5.2, U1.10 (S) |

## JP1 · USB data

Access the USB data pair · Exposes D+2, D-2, GND, VBUS · connects to U1 TS3USB30RSWR

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+2 | U1.2 (D2+) |
| 3 | D-2 | U1.6 (D2-) |
| 4 | GND | C1.2, C3.2, C4.2, C7.2, JP2.4, JP5.4, R1.2, R2.2, R3.1, R4.1, U1.4 (GND), U2.2 (GND) and 2 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C7.1, JP2.1, JP5.1, U2.1 (IN), U2.3 (EN), X1.A4B9 (VBUS), X1.B4A9 (VBUS) |

## JP2 · USB data

Access the USB data pair · Exposes D+1, D-1, GND, VBUS · connects to U1 TS3USB30RSWR

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D+1 | U1.1 (D1+) |
| 3 | D-1 | U1.7 (D1-) |
| 4 | GND | C1.2, C3.2, C4.2, C7.2, JP1.4, JP5.4, R1.2, R2.2, R3.1, R4.1, U1.4 (GND), U2.2 (GND) and 2 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C7.1, JP1.1, JP5.1, U2.1 (IN), U2.3 (EN), X1.A4B9 (VBUS), X1.B4A9 (VBUS) |

## JP5 · USB common data pair

DPH and DMH carry the USB data pair shared with the USB connector alongside VBUS and GND.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DMH | U1.5 (D-), X1.A7 (D-), X1.B7 (D-) |
| 2 | DPH | U1.3 (D+), X1.A6 (D+), X1.B6 (D+) |
| 4 | GND | C1.2, C3.2, C4.2, C7.2, JP1.4, JP2.4, R1.2, R2.2, R3.1, R4.1, U1.4 (GND), U2.2 (GND) and 2 more in the pin evidence |
| 1 | VBUS | C3.1, C4.1, C7.1, JP1.1, JP2.1, U2.1 (IN), U2.3 (EN), X1.A4B9 (VBUS), X1.B4A9 (VBUS) |
