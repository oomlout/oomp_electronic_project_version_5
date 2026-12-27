# 1.8 Inch TFT Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$2 · TFT and card SPI

IC1 buffers SCK, MOSI, both selects, DC and reset. MISO returns from Q2. Pin 1 controls LEDK via Q1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | +5V | C1.1, IC2.1 (VIN), IC2.3 (EN) |
| 6 | CARDCS_5V | IC1.9 (I) |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, IC1.8 (VSS), IC2.2 (GND), Q1.E, Q2.6 (VSS), Q2.MT1 (GND), Q2.MT2 (GND1), U$1.13 (GND2), U$1.2 (GND) and 1 more in the pin evidence |
| 2 | MISO | Q2.7 (DATA_OUT) |
| 4 | MOSI_5V | IC1.5 (I) |
| 1 | Net-(R2-Pad2) | R2.2 |
| 8 | RESET_5V | IC1.14 (I) |
| 3 | SCK_5V | IC1.3 (I) |
| 5 | TFTCS_5V | IC1.7 (I) |
| 7 | TFTDC_5V | IC1.11 (I) |
