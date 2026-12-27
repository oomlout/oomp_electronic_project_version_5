# SPI FRAM 2 and 4 Mbit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 FRAM title versus generic flash symbols · U2 FRAM title versus generic flash symbols

## JP1 · SPI access

Access the synchronous serial bus · Exposes 3.3V, GND, HOLD, MISO_3.3V, MOSI, SCK, SS and more · connects to U3 74HC4050D / U1 Generic SPI Flash

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, C3.2, U1.8 (VCC), U2.8 (VCC), U3.1 (VCC), U4.5 (OUT) |
| 7 | GND | C1.2, C3.1, C4.2, U1.4 (VSS), U2.4 (VSS), U3.8 (GND), U4.2 (GND) |
| 1 | HOLD | R1.8 (2), U3.7 (3A) |
| 5 | MISO_3.3V | U1.2 (MISO), U2.2 (MISO) |
| 4 | MOSI | U3.3 (1A) |
| 6 | SCK | U3.5 (2A) |
| 3 | SS | R1.6 (2), U3.9 (4A) |
| 9 | VIN | C4.1, R1.1, R1.2 (1), R1.3 (1), U4.1 (IN), U4.3 (EN) |
| 2 | WP | R1.7 (2), U3.11 (5A) |
