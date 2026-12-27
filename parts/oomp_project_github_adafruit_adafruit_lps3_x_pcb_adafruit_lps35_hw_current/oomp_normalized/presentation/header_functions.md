# Adafruit LPS35 HW · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pressure bus

SCK/SCL and SDI/SDA cross Q1. CS reaches D2. SDO/ADR and INT run directly to the sensor.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, Q1.2 (G), Q1.5 (G), R1.2, R3.2 (1), R3.4 (1), R4.2, U$3.1 (VDDIO), U$3.10 (VDD), U2.5 (OUT) |
| 7 | CS | D2.C |
| 3 | GND | C1.2, C3.2, C4.2, U$3.3 (GND), U$3.8 (GND), U$3.9 (GND), U2.2 (GND) |
| 8 | INT | U$3.7 (INT_DRDY) |
| 4 | SCK/SCL | Q1.6 (D), R3.8 (2) |
| 6 | SDI/SDA | Q1.3 (D), R3.6 (2) |
| 5 | SDO/ADR | R4.1, U$3.5 (SDO) |
| 1 | VIN | C1.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
