# Adafruit SPI Flash SD Card · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · SPI access

Access the synchronous serial bus · Exposes 3.3V, GND, MISO_3.3V, MOSI, SCK, SS, VIN · connects to U3 74HC4050D / U5 XTSD

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.2, U3.1 (VCC), U4.5 (OUT), U5.8 (VCC) |
| 3 | GND | C1.2, C3.1, C4.2, U3.8 (GND), U4.2 (GND), U5.4 (VSS) |
| 5 | MISO_3.3V | U5.6 (MISO/SD0) |
| 6 | MOSI | U3.3 (1A) |
| 4 | SCK | U3.5 (2A) |
| 7 | SS | R1.1, U3.9 (4A) |
| 1 | VIN | C4.1, R1.2, U4.1 (IN), U4.3 (EN) |
