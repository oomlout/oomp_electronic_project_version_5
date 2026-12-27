# Adafruit RFM+Lo Ra Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Radio antenna contact

The single contact reaches the radio antenna net.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U1-ANT) | U1.1P (ANT), X1.P (ANT) |

## JP1 · Radio digital I/O

DIO1 through DIO5 expose the radio module digital signals.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIO1 | U1.7P (DIO1) |
| 2 | DIO2 | U1.8P (DIO2) |
| 3 | DIO3 | U1.3P (DIO3) |
| 4 | DIO4 | U1.4P (DIO4) |
| 5 | DIO5 | U1.15P (DIO5) |

## JP3 · SPI access

Access the synchronous serial bus · Exposes CS_5V, DIO0, EN, GND, MISO_3V, MOSI_5V, RST_5V and more · connects to U2 74HC4050D / U1 RFM69HCW

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | CS_5V | R2.1, U2.9 (4A) |
| 4 | DIO0 | U1.6P (DIO0) |
| 3 | EN | R1.2, U3.3 (EN) |
| 2 | GND | C1.2, C2.2, C3.2, U1.16P (GND), U1.2P (GND), U1.9P (GND), U2.8 (GND), U3.2 (GND), X1.GND@1 (GND1), X1.GND@2 (GND2), X1.GND@3 (GND3), X1.GND@4 (GND4) |
| 6 | MISO_3V | U1.10P (MISO) |
| 7 | MOSI_5V | U2.3 (1A) |
| 9 | RST_5V | R3.1, U2.7 (3A) |
| 5 | SCK_5V | U2.5 (2A) |
| 1 | VIN | C3.1, R1.1, R2.2, R3.2, U3.1 (IN) |
