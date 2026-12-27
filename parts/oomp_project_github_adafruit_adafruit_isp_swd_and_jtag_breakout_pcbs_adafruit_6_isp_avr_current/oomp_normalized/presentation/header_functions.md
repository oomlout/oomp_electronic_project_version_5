# Adafruit 6 ISP AVR · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · AVR ISP clock and reset

MISO, RST and SCK reach ISP1. JP2 carries the complementary contacts.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | Net-(ISP1-MISO) | ISP1.1 (MISO) |
| 1 | Net-(ISP1-RST) | ISP1.5 (RST) |
| 2 | Net-(ISP1-SCK) | ISP1.3 (SCK) |

## JP2 · AVR ISP data and supply

MOSI, VCC and GND reach ISP1. JP1 carries clock, reset and MISO.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | Net-(ISP1-GND) | ISP1.6 (GND) |
| 2 | Net-(ISP1-MOSI) | ISP1.4 (MOSI) |
| 1 | Net-(ISP1-VCC) | ISP1.2 (VCC) |
