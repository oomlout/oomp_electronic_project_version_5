# Breakout Board for USB micro B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · USB data

Access the USB data pair · Exposes D+, D-, GND, ID, VBUS · connects to U$4 MICRO_AB_USB

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D+ | U$4.D+1 (D+) |
| 4 | D- | U$4.D-1 (D-) |
| 1 | GND | U$4.GND1 (GND) |
| 2 | ID | U$4.ID1 (USBID) |
| 5 | VBUS | U$4.VBUS1 (VBUS) |
