# Adafruit Ultimate GPS USB Micro B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB data

Access the USB data pair · Exposes D+, D-, GND, VBUS · connects to U3 CP2104 / X1 20329

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D+ | U3.3 (D+), X1.D+ |
| 2 | D- | U3.4 (D-), X1.D- |
| 1 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, R1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.P$12 (GND) and 13 more in the pin evidence |
| 4 | VBUS | C3.1, C5.1, C7.1, U2.1 (IN), U2.3 (EN), U3.7 (REGIN), U3.8 (VBUS), X1.VBUS |
