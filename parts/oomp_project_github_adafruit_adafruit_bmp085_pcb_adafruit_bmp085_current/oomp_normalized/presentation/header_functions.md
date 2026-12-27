# Adafruit BMP085 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, EOC, GND, SCL_5.0V, SDA_5.0V, XCLR_5.0V · connects to U1 BMP085 / Q1 BSS138

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, Q1.1 (G), Q2.1 (G), R1.2, R4.1, U1.P$3 (AVDD), U1.P$4 (VDD), U2.5 (OUT) |
| 1 | +5V | C2.1, R2.2, R3.1, U2.1 (IN), U2.3 (EN) |
| 6 | EOC | U1.P$2 (EOC) |
| 7 | GND | C1.2, C2.2, U1.P$1 (GND), U2.2 (GND) |
| 3 | SCL_5.0V | Q1.3 (D), R2.1 |
| 4 | SDA_5.0V | Q2.3 (D), R3.2 |
| 5 | XCLR_5.0V | D1.C |
