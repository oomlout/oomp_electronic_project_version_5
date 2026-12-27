# Spark Fun Micro SD Sniffer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pin adapter

Adapt between contact patterns · Exposes CD/DAT3, CLK, CMD, DAT0, DAT1, DAT2, GND and more · connects to U1 MICRO-SDCARD / U2 microSD Socket

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CD/DAT3 | U1.CD/DAT3, U2.2 (CS) |
| 6 | CLK | U1.CLK, U2.5 (SCK) |
| 3 | CMD | U1.CMD, U2.3 (DI) |
| 7 | DAT0 | U1.DAT0, U2.7 (DO) |
| 8 | DAT1 | U1.DAT1, U2.8 (RSV) |
| 1 | DAT2 | U1.DAT2, U2.1 (NC) |
| 4 | GND | U1.GND, U2.6 (GND), U2.CD1, U2.CD2, U2.GND1 (SHIELD), U2.GND3 (SHIELD) |
| 5 | VCC | U1.VCC (VDD), U2.4 (VCC) |
