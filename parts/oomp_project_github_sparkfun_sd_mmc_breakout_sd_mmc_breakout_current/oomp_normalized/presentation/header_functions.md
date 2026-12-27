# SD MMC Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · SD card bus

CLK, CMD and D0 through D3 expose the memory card bus with card detection and write protection.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CD | U1.CD |
| 6 | CLK | U1.5 (CLK) |
| 8 | CMD | U1.2 (CMD) |
| 3 | D0 | U1.7 (DAT0) |
| 2 | D1 | U1.8 (DAT1) |
| 10 | D2 | U1.9 (DAT2) |
| 9 | D3 | U1.1 (CD/DAT3) |
| 4 | GND | U1.3 (VSS1), U1.6 (VSS2), U1.SH@1 (SH), U1.SH@2 (SH) |
| 5 | VCC | U1.4 (VDD) |
| 1 | WP | U1.WP |
