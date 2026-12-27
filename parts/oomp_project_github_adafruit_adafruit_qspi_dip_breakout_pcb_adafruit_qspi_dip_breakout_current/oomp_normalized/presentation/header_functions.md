# Adafruit QSPI DIP Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · SPI access

Access the synchronous serial bus · Exposes 3.3V, IO3, MOSI, SCK · connects to U1 GENERIC QSPI

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | U1.8 (VCC) |
| 2 | IO3 | U1.7 (HOLD#/IO3) |
| 4 | MOSI | U1.5 (MOSI) |
| 3 | SCK | U1.6 (SCK) |

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, IO2, MISO, SS · connects to U1 GENERIC QSPI

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | U1.4 (VSS) |
| 3 | IO2 | U1.3 (WP#/IO2) |
| 2 | MISO | U1.2 (MISO) |
| 1 | SS | U1.1 (SSEL) |
