# Adafruit Si5351 A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CLK0, CLK1, CLK2, GND, SCL_5V, SDA_5V, VIN · connects to U1 Si5351A-B-GT / X1 SMACONNECTOR_EDGE

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CLK0 | U1.10 (CLK0), X1.P (ANT) |
| 6 | CLK1 | U1.9 (CLK1), X2.P (ANT) |
| 5 | CLK2 | U1.6 (CLK2), X3.P (ANT) |
| 2 | GND | C1.2, C2.2, C3.2, C5.2, U1.8 (GND), U2.2 (GND), X1.GND@1 (GND4), X1.GND@2 (GND3), X1.GND@3 (GND2), X1.GND@4 (GND1), X2.GND@1 (GND4), X2.GND@2 (GND3) and 6 more in the pin evidence |
| 4 | SCL_5V | Q2.3 (D), R8.1 |
| 3 | SDA_5V | Q1.3 (D), R7.1 |
| 1 | VIN | C5.1, R7.2, R8.2, U2.1 (IN), U2.3 (EN) |
