# RFM69 HCW BOB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Antenna feed

Exposes ANT, GND · connects to U1 RFM69HCW

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/antenna`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ANT | U1.9 (ANT) |
| 1 | GND | C1.2, C2.2, JP1.2, U1.1 (GND), U1.10 (GND), U1.8 (GND) |
| 3 | GND | C1.2, C2.2, JP1.2, U1.1 (GND), U1.10 (GND), U1.8 (GND) |

## JP3 · Radio digital I/O

DIO0 provides separate access to the first radio digital signal.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIO0 | U1.14 (DIO0) |

## JP1 · Power rails

Exposes 3.3V, GND

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, U1.13 (3.3V) |
| 2 | GND | C1.2, C2.2, JP5.1, JP5.3, U1.1 (GND), U1.10 (GND), U1.8 (GND) |

## JP2 · SPI access

Access the synchronous serial bus · Exposes MISO, MOSI, NSS, RESET, SCK · connects to U1 RFM69HCW

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MISO | U1.2 (MISO) |
| 2 | MOSI | U1.3 (MOSI) |
| 4 | NSS | U1.5 (NSS) |
| 5 | RESET | U1.6 (RESET) |
| 3 | SCK | U1.4 (SCK) |

## JP4 · Radio digital I/O

DIO1 through DIO5 expose the radio module digital signals.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIO1 | U1.15 (DIO1) |
| 2 | DIO2 | U1.16 (DIO2) |
| 3 | DIO3 | U1.11 (DIO3) |
| 4 | DIO4 | U1.12 (DIO4) |
| 5 | DIO5 | U1.7 (DIO5) |
