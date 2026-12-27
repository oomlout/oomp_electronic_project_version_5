# Spark Fun AVR Programming Adapter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## SL1 · SPI programming pins

MISO, MOSI, SCK and RESET appear with supply and ground in a six-contact programming layout.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 5V | U$1.2, U$2.2 |
| 6 | GND | U$1.10, U$1.4, U$1.6, U$1.8, U$2.6 |
| 4 | MISO | U$1.9, U$2.1 |
| 1 | MOSI | U$1.1, U$2.4 |
| 2 | RESET | U$1.5, U$2.5 |
| 3 | SCK | U$1.7, U$2.3 |
