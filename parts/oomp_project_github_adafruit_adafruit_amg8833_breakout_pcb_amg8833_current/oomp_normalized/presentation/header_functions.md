# AMG8833 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Thermal array

SCL and SDA reach the translated sensor bus. INT goes directly to pin 6.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, C6.1, Q1.1 (G), Q2.1 (G), R1.2, R3.2, R4.2, R5.2, U1.13 (VPP), U1.9 (VDD), U2.5 (OUT) |
| 3 | GND | C1.2, C3.2, C4.2, C5.1, C6.2, R2.1, SJ1.1, U1.6 (GND), U2.2 (GND) |
| 6 | INT | R1.1, U1.4 (INT) |
| 5 | SCL | Q1.3 (D), R7.1 |
| 4 | SDA | Q2.3 (D), R6.1 |
| 1 | VIN | C5.2, R6.2, R7.2, U2.1 (IN), U2.3 (EN) |

## JP2 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP2-Pad1) | — |
| 2 | unconnected-(JP2-Pad2) | — |
| 3 | unconnected-(JP2-Pad3) | — |
| 4 | unconnected-(JP2-Pad4) | — |
| 5 | unconnected-(JP2-Pad5) | — |
| 6 | unconnected-(JP2-Pad6) | — |
