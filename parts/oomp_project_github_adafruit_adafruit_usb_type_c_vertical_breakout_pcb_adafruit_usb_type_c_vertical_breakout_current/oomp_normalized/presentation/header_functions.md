# Adafruit USB Type C Vertical Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB data

Access the USB data pair · Exposes CC1, CC2, D+, D-, GND, SBU1, SBU2 and more · connects to X1 USB Type C / R1 5.1K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CC1 | JP2.4, R1.2, X1.A5 (CC1) |
| 8 | CC2 | JP2.8, R2.2, X1.B5 (CC2) |
| 5 | D+ | JP2.5, X1.A6 (D+), X1.B6 (D+) |
| 6 | D- | JP2.6, X1.A7 (D-), X1.B7 (D-) |
| 1 | GND | JP2.1, R1.1, R2.1, X1.A1 (GND), X1.A12 (GND), X1.B1 (GND), X1.B12 (GND), X1.P$1 (GND), X1.P$2 (GND), X1.P$3 (GND), X1.P$4 (GND) |
| 3 | SBU1 | JP2.3, X1.A8 (SBU1) |
| 7 | SBU2 | JP2.7, X1.B8 (SBU2) |
| 2 | VBUS | JP2.2, X1.A4 (VBUS), X1.A9 (VBUS), X1.B4 (VBUS), X1.B9 (VBUS) |

## JP2 · USB data

Access the USB data pair · Exposes CC1, CC2, D+, D-, GND, SBU1, SBU2 and more · connects to X1 USB Type C / R1 5.1K

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CC1 | JP1.4, R1.2, X1.A5 (CC1) |
| 8 | CC2 | JP1.8, R2.2, X1.B5 (CC2) |
| 5 | D+ | JP1.5, X1.A6 (D+), X1.B6 (D+) |
| 6 | D- | JP1.6, X1.A7 (D-), X1.B7 (D-) |
| 1 | GND | JP1.1, R1.1, R2.1, X1.A1 (GND), X1.A12 (GND), X1.B1 (GND), X1.B12 (GND), X1.P$1 (GND), X1.P$2 (GND), X1.P$3 (GND), X1.P$4 (GND) |
| 3 | SBU1 | JP1.3, X1.A8 (SBU1) |
| 7 | SBU2 | JP1.7, X1.B8 (SBU2) |
| 2 | VBUS | JP1.2, X1.A4 (VBUS), X1.A9 (VBUS), X1.B4 (VBUS), X1.B9 (VBUS) |
