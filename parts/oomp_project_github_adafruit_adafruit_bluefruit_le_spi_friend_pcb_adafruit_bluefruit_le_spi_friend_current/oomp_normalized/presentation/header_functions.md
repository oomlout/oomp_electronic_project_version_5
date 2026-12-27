# Adafruit Bluefruit LE SPI Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · SPI and control

SCK and MOSI reach IC1. MISO and IRQ return directly. SWDIO/RST crosses Q1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS_5V | D3.C |
| 6 | DFU_3V | U1.24 (P0.07) |
| 8 | GND | C1.2, C3.2, C4.2, D1.C, D2.C, IC1.2 (GND), U1.1 (GND), U1.13 (GND), U1.16 (P0.30), U1.2 (GND), U1.25 (GND), U1.42 (GND) and 1 more in the pin evidence |
| 5 | IRQ_3V | U1.8 (P0.25) |
| 2 | MISO_3V | U1.5 (P0.22) |
| 3 | MOSI_5V | IC1.3 (2A) |
| 1 | SCK_5V | IC1.1 (1A) |
| 7 | SWDIO/RST_5V | Q1.3 (D), R3.2 |
| 9 | VIN | C3.1, R3.1, U2.1 (IN), U2.3 (EN) |
