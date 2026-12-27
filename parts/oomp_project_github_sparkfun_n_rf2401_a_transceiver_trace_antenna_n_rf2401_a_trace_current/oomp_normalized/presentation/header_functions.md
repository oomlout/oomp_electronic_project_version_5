# SparkFun nRF2401A Transceiver with Trace Antenna · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Radio clock and data

Connect CLK1 and DATA with CE, CS, DR1 and the supply rails.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CE | U1.1 (CE) |
| 5 | CLK1 | U1.7 (CLK1) |
| 3 | CS | U1.5 (CS) |
| 6 | DATA | U1.8 (DATA) |
| 4 | DR1 | U1.6 (DR1) |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.1, C9.1, R2.2, U1.0 (VSS), U1.10 (VSS), U1.16 (VSS_PA) and 3 more in the pin evidence |
| 1 | VCC | C8.2, C9.2, U1.17 (VDD), U1.21 (VDD), U1.23 (PWR_UP), U1.24 (VDD) |
