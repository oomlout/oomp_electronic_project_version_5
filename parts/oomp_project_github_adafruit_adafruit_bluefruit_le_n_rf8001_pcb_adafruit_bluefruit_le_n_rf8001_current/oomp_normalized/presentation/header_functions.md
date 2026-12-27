# Adafruit Bluefruit LE n RF8001 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI and control

SCK, MOSI, RESET and REQN reach U3. MISO, RDYN and ACTIVE reach U1 directly.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ACTIVE | U1.6 (ACTIVE) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C6.1, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.1 and 14 more in the pin evidence |
| 2 | MISO | U1.14 (MISO) |
| 3 | MOSI | U3.3 (1A) |
| 5 | RDYN | R2.1, U1.16 (RDYN) |
| 4 | REQN | U3.5 (2A) |
| 7 | RESET | U3.9 (4A) |
| 1 | SCK | U3.7 (3A) |
| 8 | VDD | C9.1, C12.1, C17.1, FB1.1 (P$1), R2.2, U1.1 (VDD), U1.9 (VDD), U2.5 (OUT), U3.1 (VCC) |
| 10 | VIN | C16.1, U2.1 (IN), U2.3 (EN) |
