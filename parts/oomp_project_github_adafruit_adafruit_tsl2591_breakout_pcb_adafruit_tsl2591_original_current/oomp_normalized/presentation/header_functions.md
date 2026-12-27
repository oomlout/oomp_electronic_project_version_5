# Adafruit TSL2591 Original · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VIN · connects to U1 TSL2591 / Q2 BSS138

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.1, Q1.1 (G), Q2.1 (G), R2.2, R3.2, U1.5 (VDD), U2.5 (OUT) |
| 2 | GND | C2.2, C3.2, U1.3 (GND), U2.2 (GND) |
| 4 | INT | U1.2 (INT) |
| 6 | SCL | Q2.3 (D), R5.1 |
| 5 | SDA | Q1.3 (D), R4.1 |
| 1 | VIN | C2.1, R4.2, R5.2, U2.1 (IN), U2.3 (EN) |
