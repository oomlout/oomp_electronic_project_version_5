# SparkFun Magnetic Imaging Tile - 8x8 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm AD7680 versus AD7940 at U106 before interpreting serial results.

## J1 · Readout

SCLK, CS and MISO reach U106. No MOSI line. OUT is analog. CCLK and CCLR reach U104.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, U01.1 (VCC) and 70 more in the pin evidence |
| 2 | CCLK | U104.11 (CCLK), U104.13 (RCLK) |
| 4 | CS | U106.6 (CS) |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, U01.3 (GND) and 72 more in the pin evidence |
| 5 | MISO | U106.5 (MISO) |
| 7 | OUT | U08.1 (COM), U18.1 (COM), U19.1 (COM), U28.1 (COM), U106.3 (AN_IN) |
| 6 | SCLK | U106.4 (SCLK) |
| 3 | ~{CCLR} | U104.10 (~{CCLR}) |
