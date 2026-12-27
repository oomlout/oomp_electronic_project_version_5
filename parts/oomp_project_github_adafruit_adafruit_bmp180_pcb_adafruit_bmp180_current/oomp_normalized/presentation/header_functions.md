# Adafruit BMP180 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, GND, SCL_5.0V, SDA_5.0V · connects to Q1 BSS138 / R2 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, Q1.1 (G), Q2.1 (G), R1.2, R4.1, U2.5 (OUT), U3.P$2 (VDD), U3.P$3 (VDDIO) |
| 1 | +5V | C2.1, R2.2, R3.1, U2.1 (IN), U2.3 (EN) |
| 3 | GND | C1.2, C2.2, U2.2 (GND), U3.P$7 (GND) |
| 4 | SCL_5.0V | Q1.3 (D), R2.1 |
| 5 | SDA_5.0V | Q2.3 (D), R3.2 |
