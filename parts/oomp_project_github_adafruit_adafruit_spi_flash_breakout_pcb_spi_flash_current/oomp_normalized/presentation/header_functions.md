# SPI Flash · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · SPI access

Access the synchronous serial bus · Exposes 3.3V, GND, MISO_3.3V, MOSI, SCK, SS, VIN · connects to U3 74HC4050D / U1 Generic SPI Flash

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C1.1, C3.2, U1.3 (WP#/IO2), U1.7 (HOLD#/IO3), U1.8 (VCC), U3.1 (VCC), U4.5 (OUT) |
| 5 | GND | C1.2, C3.1, C4.2, U1.4 (VSS), U3.11 (5A), U3.14 (6A), U3.8 (GND), U3.9 (4A), U4.2 (GND) |
| 3 | MISO_3.3V | U1.2 (MISO) |
| 2 | MOSI | U3.3 (1A) |
| 4 | SCK | U3.5 (2A) |
| 1 | SS | R1.1, U3.7 (3A) |
| 7 | VIN | C4.1, R1.2, U4.1 (IN), U4.3 (EN) |
