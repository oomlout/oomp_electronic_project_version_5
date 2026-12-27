# Adafruit OLED 128x32 Mono I2 C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · OLED bus and reset

Pins 5 and 6 carry SCL and SDA through Q2 and Q1. Pin 4 reaches D1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.2 (P$2), C4.2 (P$2), LCD1.5 (VBAT), LCD1.8 (VDD), Q1.1 (G), Q2.1 (G), R4.2, R5.2, R7.2, U1.5 (OUT) |
| 3 | GND | C3.1 (P$1), C4.1 (P$1), C5.1 (P$1), C6.1 (P$1), C7.2 (P$2), LCD1.7 (VSS), R3.1, U1.2 (GND) |
| 4 | RES_5.0V | D1.C |
| 5 | SCL_5.0V | Q2.3 (D), R9.1 |
| 6 | SDA_5.0V | Q1.3 (D), R8.1 |
| 1 | VIN | C7.1 (P$1), R8.2, R9.2, U1.1 (IN), U1.3 (EN) |
