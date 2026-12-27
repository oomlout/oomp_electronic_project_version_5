# Serial Alphanumeric Display Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · Binary Eagle pair prevents independent verification of original signal and gate assignments. Recover XML or an independent native export.

## OUTPUT0 · Display chain output

SDO reaches U3. CLK, LE, OE, VCC and GND are shared with the other header. Converted evidence only.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CLK | INPUT0.2, U3.3 (CLK) |
| 6 | GND | C1.C (-), C2.2, INPUT0.6, R1.1, R2.1, U2.2 (GND), U3.1 (GND), U3.EP (GND) |
| 3 | LE | INPUT0.3, U3.4 (LE) |
| 4 | OE | INPUT0.4, U3.21 (~{OE}) |
| 1 | SDO | U3.22 (SDO) |
| 5 | VCC | C1.A (+), INPUT0.5, U1.18 (VCC), U1.6 (VCC), U2.1 (IN), U2.3 (EN) |

## INPUT0 · Display chain input

SDI reaches U3. CLK, LE, OE, VCC and GND are shared with the other header. Converted evidence only.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CLK | OUTPUT0.2, U3.3 (CLK) |
| 6 | GND | C1.C (-), C2.2, OUTPUT0.6, R1.1, R2.1, U2.2 (GND), U3.1 (GND), U3.EP (GND) |
| 3 | LE | OUTPUT0.3, U3.4 (LE) |
| 4 | OE | OUTPUT0.4, U3.21 (~{OE}) |
| 1 | SDI | U3.2 (SDI) |
| 5 | VCC | C1.A (+), OUTPUT0.5, U1.18 (VCC), U1.6 (VCC), U2.1 (IN), U2.3 (EN) |
