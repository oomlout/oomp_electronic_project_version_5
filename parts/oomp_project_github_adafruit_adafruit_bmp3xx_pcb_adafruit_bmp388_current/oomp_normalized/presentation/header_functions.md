# Adafruit BMP388 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · BMP388 bus and interrupt

SCK/SCL and SDI/SDA pass Q1. CS reaches D2. SDO/ADR and INT reach IC1 directly.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, IC1.1 (VDDIO), IC1.10 (VDD), Q1.2 (G), Q1.5 (G), R1.2, R3.2 (1), R3.4 (1), R4.2, U2.5 (OUT) |
| 7 | CS | D2.C |
| 3 | GND | C1.2, C2.2, C3.2, IC1.3 (GND), IC1.8 (GND), IC1.9 (GND), U2.2 (GND) |
| 8 | INT | IC1.7 (INT) |
| 4 | SCK/SCL | Q1.6 (D), R3.8 (2) |
| 6 | SDI/SDA | Q1.3 (D), R3.6 (2) |
| 5 | SDO/ADR | IC1.5 (SDO), R4.1 |
| 1 | VIN | C1.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
