# Adafruit TFT144 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT and card SPI

IC1 buffers SCK, MOSI, both selects, DC and reset. MISO returns from Q2. LITE drives Q3.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C2.1, C4.1, IC1.1 (VDD), IC2.5 (VOUT), Q2.4 (VDD), R3.2, TFT2.12 (VCC), TFT2.13 (LEDA), TFT2.5 (VCC) |
| 1 | +5V | C1.1, IC2.1 (VIN), IC2.3 (EN) |
| 10 | CARDCS_5V | IC1.9 (I) |
| 3 | GND | C1.2, C2.2, C4.2, IC1.8 (VSS), IC2.2 (GND), Q2.6 (VSS), Q2.MT1 (GND), Q2.MT2 (GND1), Q3.2 (S), TFT2.1 (GND), TFT2.11 (GND), TFT2.15 (GND) and 2 more in the pin evidence |
| 11 | LITE | Q3.1 (G), R3.1 |
| 5 | MISO | Q2.7 (DATA_OUT) |
| 6 | MOSI_5V | IC1.5 (I) |
| 8 | RESET_5V | IC1.14 (I) |
| 4 | SCK_5V | IC1.3 (I) |
| 7 | TFTCS_5V | IC1.7 (I) |
| 9 | TFTDC_5V | IC1.11 (I) |
