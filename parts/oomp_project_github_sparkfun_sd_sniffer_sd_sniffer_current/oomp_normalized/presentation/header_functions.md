# SD Sniffer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · SD card bus

CLK, CMD and D0 through D3 expose the memory card bus with card detection and write protection.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CD | U1.CD |
| 7 | CLK | U1.5 (CLK), U2.5 (CLK) |
| 3 | CMD | U1.2 (CMD), U2.2 (CMD) |
| 9 | D0 | U1.7 (DAT0), U2.7 (DAT0) |
| 10 | D1 | U1.8 (DAT1), U2.8 (DAT1) |
| 1 | D2 | U1.9 (DAT2), U2.9 (DAT2) |
| 2 | D3 | U1.1 (CD/DAT3), U2.1 (CD/DAT3) |
| 4 | GND | SJ1.1, U1.3 (VSS1), U1.SH@1 (SH), U1.SH@2 (SH), U2.3 (VSS1) |
| 6 | VCC | U1.4 (VDD), U2.4 (VDD) |
| 8 | VSS2 | SJ1.2, U1.6 (VSS2), U2.6 (VSS2) |
| 11 | WP | U1.WP |
