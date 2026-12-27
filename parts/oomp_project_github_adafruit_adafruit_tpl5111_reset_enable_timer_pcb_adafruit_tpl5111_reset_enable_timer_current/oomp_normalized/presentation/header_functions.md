# Adafruit TPL5111 Reset Enable Timer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Timer control

Pins 3 to 5 expose DELAY, ENOUT from DRVN and DONE. Pins 1 and 2 share B1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DELAY | SJ2.2, SW1.B (S), SW1.B' (S1), U1.3 (DELAY) |
| 5 | DONE | R1.2, U1.4 (DONE) |
| 4 | ENOUT | SJ1.2, U1.5 (DRVN) |
| 2 | GND | B1.1 (-), C1.2, R1.1, R2.1, U1.2 (GND), VR1.3 (E) |
| 1 | VBAT | B1.2 (+), C1.1, SW1.A (P), SW1.A' (P1), U1.1 (VDD), U1.6 (EN) |
