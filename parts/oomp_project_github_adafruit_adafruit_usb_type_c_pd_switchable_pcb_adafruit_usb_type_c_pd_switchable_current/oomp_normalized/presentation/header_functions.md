# Adafruit USB Type C PD Switchable · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB power switch gate

The two pins expose Q1 gate and VBUS. Their connection depends on external wiring.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(Q1-G) | Q1.4 (G), R4.2, R5.2 |
| 1 | VBUS | Q1.1 (S), Q1.2 (S), Q1.3 (S), R3.2, R5.1, X1.A4B9 (VBUS), X1.B4A9 (VBUS) |

## JP2 · USB data

Access the USB data pair · Exposes D+, D- · connects to X1 USB Type C / X3 HUSB238

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D+ | X1.A6 (D+), X1.B6 (D+), X3.2 (D+) |
| 2 | D- | X1.A7 (D-), X1.B7 (D-), X3.3 (D-) |
