# Adafruit MPR pressure sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, EOC, GND, RESET, SCL, SDA, VIN · connects to Q2 2N7002D / U$18 MPR_SERIES_I2C_PRESSURE

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R1.2, R3.2 (1), R3.4 (1), U$18.12 (VDD), U2.5 (OUT) |
| 6 | EOC | U$18.8 (EOC) |
| 3 | GND | C1.2, C2.2, C3.2, U$18.10 (GND), U2.2 (GND) |
| 7 | RESET | D1.C |
| 4 | SCL | Q2.6 (D), R3.8 (2) |
| 5 | SDA | Q2.3 (D), R3.6 (2) |
| 1 | VIN | C2.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
