# Adafruit Ultimate GPS USB C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB data

Access the USB data pair · Exposes D+, D-, GND, VBUS · connects to X2 USB Type C / U3 CP210X

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D+ | U3.3 (D+), X2.A6 (D+), X2.B6 (D+) |
| 2 | D- | U3.4 (D-), X2.A7 (D-), X2.B7 (D-) |
| 1 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, R1.1, R6.1, R7.1, R8.1 and 11 more in the pin evidence |
| 4 | VBUS | C3.1, C5.1, C7.1, R9.2, U2.1 (IN), U2.3 (EN), U3.7 (REGIN), X2.A4B9 (VBUS), X2.B4A9 (VBUS) |
