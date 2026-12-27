# oled block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · System rail

Access Edison VSYS and ground shared with the display supply.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C4.2, C5.2, C6.2, OLED1.1 (GND), OLED1.10 (BS2), OLED1.27 (VLSS), OLED1.28 (GND), OLED1.7 (VSS), OLED1.9 (BS1), R1.1, S1.B2 (2) and 8 more in the pin evidence |
| 2 | VSYS | C6.1, OLED1.6 (VBAT), J1.2 (VSYS), J1.4 (VSYS), J1.6 (VSYS) |
