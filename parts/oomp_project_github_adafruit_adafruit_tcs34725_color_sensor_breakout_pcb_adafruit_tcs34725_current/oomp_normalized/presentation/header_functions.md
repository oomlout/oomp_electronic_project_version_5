# Adafruit TCS34725 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, GND, INT, LED_EN, SCL_5V, SDA_5V, VIN · connects to U1 TCS34725 / Q3 BSS138

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C1.1 (P$1), C2.1 (P$1), Q1.1 (G), Q2.1 (G), R1.2, R2.2, R5.1, R6.2, U1.P$1 (VDD), U2.5 (OUT) |
| 2 | GND | C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), Q3.2 (S), U1.P$3 (GND), U2.2 (GND) |
| 6 | INT | U1.P$5 (INT) |
| 7 | LED_EN | Q3.1 (G), R6.1 |
| 4 | SCL_5V | Q2.3 (D), R4.1 |
| 5 | SDA_5V | Q1.3 (D), R3.1 |
| 1 | VIN | C3.1 (P$1), R3.2, R4.2, U2.1 (IN), U2.3 (EN) |
