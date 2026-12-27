# Adafruit SPI FRAM · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access

Access the synchronous serial bus · Exposes CS, GND, HOLD, MISO, MOSI, SCK, VCC and more · connects to U1 MB85RS64VPNF-G-JNERE1

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CS | U1.1 (CS) |
| 7 | GND | C1.2, U1.4 (GND) |
| 6 | HOLD | R2.1, U1.7 (HOLD) |
| 4 | MISO | U1.2 (MISO) |
| 3 | MOSI | U1.5 (MOSI) |
| 5 | SCK | U1.6 (SCK) |
| 8 | VCC | C1.1, R2.2, U1.8 (VCC) |
| 1 | WP | U1.3 (WP) |
