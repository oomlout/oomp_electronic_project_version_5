# adafruit flora mainboard 2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** CN1 MiniB value differs from the Micro USB 20329 symbol and package. Verify the connector.

## JP1 · SPI programming

Access MISO, MOSI, SCK, reset and ground. Pin 2 has no assigned supply in this CAD.

[Highlight B20](functional_blocks.html#B20) · Physical role `programming/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BATT0.2 (1), BOOT0.2 (S), BOOT0.4 (S1), C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND and 25 more in the pin evidence |
| 1 | MISO | IC1.11 (PB3(PDO/MISO)) |
| 4 | MOSI | IC1.10 (PB2(PDI/MISO)) |
| 5 | RST | BOOT0.1 (P), BOOT0.3 (P1), IC1.13 (/RESET) |
| 3 | SCK | IC1.9 (PB1(SCK)) |
| 2 | unconnected-(JP1-Pad2) | — |
