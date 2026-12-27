# Adafruit Sunken USB Type C Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB data

Access the USB data pair · Exposes CC1, CC2, D+, D-, GND, SBU1, SBU2 and more · connects to X1 USB Type C / R2 5.1K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CC1 | R2.2, X1.A5 (CC1) |
| 8 | CC2 | R1.2, X1.B5 (CC2) |
| 6 | D+ | X1.A6 (D+), X1.B6 (D+) |
| 5 | D- | X1.A7 (D-), X1.B7 (D-) |
| 1 | GND | R1.1, R2.1, X1.A1B12 (GND), X1.B1A12 (GND) |
| 7 | SBU1 | X1.A8 (SBU1) |
| 3 | SBU2 | X1.B8 (SBU2) |
| 2 | VBUS | X1.A4B9 (VBUS), X1.B4A9 (VBUS) |
