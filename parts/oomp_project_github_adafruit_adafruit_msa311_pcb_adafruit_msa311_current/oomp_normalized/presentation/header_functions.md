# Adafruit MSA311 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** MSA311 project versus MSA301 device. Verify fitted variant against the source BOM and exact device pinout.

## JP1 · Motion bus

SCL and SDA cross Q2 to IC1. INT reaches pin 6 directly.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, D1.A, IC1.3 (VDDIO), IC1.7 (VDD), Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), IC1.9 (GND), R1.2, U2.2 (GND) |
| 6 | INT | IC1.5 (INT) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
