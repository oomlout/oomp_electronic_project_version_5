# ISP Pogo Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI programming pins

MISO, MOSI, SCK and RESET appear with supply and ground in a six-contact programming layout.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +5 | J1.P$2 (2), J2.2 |
| 1 | GND | J1.P$6 (6), J2.6 |
| 6 | MISO | J1.P$1 (1), J2.1 |
| 2 | MOSI | J1.P$4 (4), J2.4 |
| 4 | RESET | J1.P$5 (5), J2.5 |
| 5 | SCK | J1.P$3 (3), J2.3 |
