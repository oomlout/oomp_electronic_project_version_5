# Adafruit USB C microlipo charger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · USB data

Access the USB data pair · Exposes 5V, D+, D-, GND, VBAT · connects to X2 USB_C

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.1, LED1.A, U1.4 (VDD), X2.A4B9 (VBUS), X2.B4A9 (VBUS) |
| 3 | D+ | X2.A6 (D+), X2.B6 (D+) |
| 2 | D- | X2.A7 (D-), X2.B7 (D-) |
| 4 | GND | C1.2, C2.2, CN2.1, LED2.C, R3.2, R4.2, R5.1, R6.1, U1.2 (VSS), X2.A1B12 (GND), X2.B1A12 (GND) |
| 5 | VBAT | C2.1, CN2.2, U1.3 (VBAT) |
