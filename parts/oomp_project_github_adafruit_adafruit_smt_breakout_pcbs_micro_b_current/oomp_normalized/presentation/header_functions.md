# micro B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · USB data

Access the USB data pair · Exposes D+, D-, GND, ID, VBUS · connects to X2 USBMICRO_20329

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D+ | X2.D+ |
| 4 | D- | X2.D- |
| 1 | GND | X2.BASE@1 (GND), X2.BASE@2 (GND), X2.GND, X2.SPRT@1 (GND), X2.SPRT@2 (GND), X2.SPRT@3 (GND), X2.SPRT@4 (GND) |
| 2 | ID | X2.ID |
| 5 | VBUS | X2.VBUS |
