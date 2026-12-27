# Lily Mini Protosnap · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · USB rail contact

USB5V reaches the USB connector VCC and regulator U2 IN and EN.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | USB5V | JP1.VBUS (VCC), Q1.1 (G), R1.2, U2.1 (IN), U2.3 (EN) |
