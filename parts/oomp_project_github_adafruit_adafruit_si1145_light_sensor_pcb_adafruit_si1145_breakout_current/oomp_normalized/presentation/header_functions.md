# Adafruit Si1145 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, GND, INT, LED, SCL, SDA · connects to U1 SI1145 / Q1 BSS138

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C1.1, Q1.1 (G), Q2.1 (G), R1.2, R4.1, R5.2, U1.3 (VDD), U1.6 (LED2), U1.7 (LED3), U2.5 (OUT) |
| 1 | +5V | C2.1, R2.2, R3.1, U2.1 (IN), U2.3 (EN) |
| 2 | GND | C1.2, C2.2, U1.8 (GND), U2.2 (GND) |
| 4 | INT | R5.1, U1.4 (INT) |
| 5 | LED | U1.9 (LED1) |
| 6 | SCL | Q1.3 (D), R2.1 |
| 7 | SDA | Q2.3 (D), R3.2 |
