# Spark Fun Transceiver Breakout RPSMA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access

Access the synchronous serial bus · Exposes CE, CSN, GND, IQR, MISO, MOSI, RAW and more · connects to U1 NRF24L01SMD

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CE | U1.1 (CE) |
| 3 | CSN | U1.2 (CSN) |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.1, C8.1, C9.1, C10.C (-), J$1.GND@0 (GND), J$1.GND@1 (GND), J$1.GND@2 (GND) and 8 more in the pin evidence |
| 7 | IQR | U1.6 (IRQ) |
| 6 | MISO | U1.5 (MISO) |
| 5 | MOSI | U1.4 (MOSI) |
| 1 | RAW | U2.1 (IN), U2.3 (EN) |
| 4 | SCK | U1.3 (SCK) |
