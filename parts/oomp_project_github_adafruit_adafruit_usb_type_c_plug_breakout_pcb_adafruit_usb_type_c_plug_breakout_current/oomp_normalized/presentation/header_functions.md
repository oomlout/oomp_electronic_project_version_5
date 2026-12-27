# Adafruit USB Type C Plug Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · USB data

Access the USB data pair · Exposes CC1, D+, D-, GND, VBUS · connects to X1 USB Type C Plug / SJ1 SOLDERJUMPERCLOSED

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CC1 | SJ1.1, X1.A5 (CC1) |
| 3 | D+ | X1.A6 (D+) |
| 2 | D- | X1.A7 (D-) |
| 1 | GND | R2.1, X1.A1 (GND), X1.A12 (GND), X1.B12 (GND) |
| 5 | VBUS | X1.A4 (VBUS), X1.B9 (VBUS) |
