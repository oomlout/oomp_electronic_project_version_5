# Adafruit BMP183 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · BMP183 SPI

Pins 4/6/7 reach SCK, SDI and CSB through D2/D3/D1. Pin 5 carries SDO directly. +5V, +3V3 and GND are exposed.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, R1.2, R4.1, U2.5 (OUT), U3.2 (VDD), U3.3 (VDDIO) |
| 1 | +5V | C2.1, U2.1 (IN), U2.3 (EN) |
| 7 | CS_5V | D1.C |
| 3 | GND | C1.2, C2.2, U2.2 (GND), U3.7 (GND) |
| 4 | SCK_5.0V | D2.C |
| 6 | SDI_5.0V | D3.C |
| 5 | SDO | U3.4 (SDO) |
