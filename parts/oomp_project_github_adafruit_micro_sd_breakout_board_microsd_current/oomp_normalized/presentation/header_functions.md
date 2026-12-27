# MicroSD Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · MicroSD SPI

CLK, CS, DI and DO carry the serial card interface with CD for card detection.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.+, IC1.1 (VDD), IC2.5 (VOUT), X1.4 (VDD) |
| 8 | CD | X1.CD1 (CARD_DETECT) |
| 4 | CLK | IC1.3 (I), IC1.9 (I) |
| 7 | CS | IC1.7 (I) |
| 6 | DI | IC1.5 (I) |
| 5 | DO | X1.7 (DATA_OUT) |
| 3 | GND | C1.-, C2.2, IC1.11 (I), IC1.14 (I), IC1.8 (VSS), IC2.2 (GND), X1.6 (VSS), X1.MT1 (GND), X1.MT2 (GND1) |
| 1 | VCC | C2.1, IC2.1 (VIN), IC2.3 (EN) |
