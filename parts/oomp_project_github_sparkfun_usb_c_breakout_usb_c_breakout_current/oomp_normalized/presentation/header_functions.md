# USB C Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · USB data

Access the USB data pair · Exposes CC1, CC2, D+, D-, GND, VBUS · connects to J2 USB_C16PIN / R4 5.1k

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CC1 | J2.A5 (CC1), R4.2 |
| 1 | CC2 | J2.B5 (CC2), R1.2 |
| 2 | D+ | J2.A6 (D+), J2.B6 (D+) |
| 3 | D- | J2.A7 (D-), J2.B7 (D-) |
| 5 | GND | J2.GND, J2.GND2 (GND), R1.1, R4.1 |
| 6 | VBUS | J2.VBUS1 (VBUS), J2.VBUS2 (VBUS) |
