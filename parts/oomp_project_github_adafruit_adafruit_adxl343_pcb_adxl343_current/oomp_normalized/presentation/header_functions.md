# ADXL343 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CS, GND, INT1, INT2, SCL, SDA/SDIO and more · connects to U1 ADXL343 / Q3 2N7002D

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q3.2 (G), Q3.5 (G), R5.2, R8.2 (1), R8.4 (1), U1.1 (VDD(I/O)), U1.6 (VIN), U2.5 (OUT) |
| 7 | CS | D1.C |
| 3 | GND | C1.2, C2.2, C3.2, R6.1, U1.2 (GND), U1.4 (GND), U1.5 (GND), U2.2 (GND) |
| 8 | INT1 | U1.8 (INT1) |
| 9 | INT2 | U1.9 (INT2) |
| 4 | SCL | Q3.6 (D), R8.8 (2) |
| 5 | SDA/SDIO | Q3.3 (D), R8.6 (2) |
| 6 | SDO | R6.2, U1.12 (ADDR/SDO) |
| 1 | VIN | C2.1, R8.1, R8.3 (1), U2.1 (IN), U2.3 (EN) |
