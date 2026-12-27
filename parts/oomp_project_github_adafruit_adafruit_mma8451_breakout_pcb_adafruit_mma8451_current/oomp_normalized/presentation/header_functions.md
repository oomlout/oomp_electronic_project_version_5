# Adafruit MMA8451 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, GND, INT1, INT2, SA0, SCL and more · connects to U1 MMA8451 / Q1 BSS138

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | +3V3 | C1.1, C3.1, Q1.1 (G), Q2.1 (G), R3.2, R4.1, R5.2, U1.1 (VDDIO), U1.14 (VDD), U2.5 (OUT) |
| 8 | +5V | C2.1, R1.2, R2.1, U2.1 (IN), U2.3 (EN) |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, U1.10 (GND), U1.12 (GND), U1.5 (GND), U2.2 (GND) |
| 4 | INT1 | U1.11 (INT1) |
| 5 | INT2 | U1.9 (INT2) |
| 1 | SA0 | R5.1, U1.7 (SA0) |
| 3 | SCL | Q1.3 (D), R1.1 |
| 2 | SDA | Q2.3 (D), R2.2 |
