# TSL2561 5V Rev A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, ADDR, GND, INT, SCL_5V, SDA_5V, VIN · connects to U1 LIGHT_TSL2561 / Q2 BSS138

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.1, Q1.1 (G), Q2.1 (G), R2.2, R3.2, SJ1.1, U1.VDD (3.3V), U2.5 (OUT) |
| 4 | ADDR | SJ1.2, U1.ADR (ADDRSEL) |
| 2 | GND | C2.2, C3.2, SJ1.3, U1.VSS (GND), U2.2 (GND) |
| 5 | INT | U1.INT |
| 7 | SCL_5V | Q2.3 (D), R5.1 |
| 6 | SDA_5V | Q1.3 (D), R4.1 |
| 1 | VIN | C2.1, R4.2, R5.2, U2.1 (IN), U2.3 (EN) |
