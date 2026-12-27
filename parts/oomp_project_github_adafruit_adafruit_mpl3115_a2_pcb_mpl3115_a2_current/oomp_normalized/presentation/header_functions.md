# MPL3115 A2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Pressure bus

SCL and SDA cross the two MOSFETs. Pins 4 and 5 take INT2 and INT1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C4.1, IC1.P$1 (VDD), IC1.P$4 (VDDIO), Q1.1 (G), Q2.1 (G), R5.1, R6.2, U2.5 (OUT) |
| 1 | +5V | C3.1, R3.2, R4.1, U2.1 (IN), U2.3 (EN) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, IC1.P$3 (GND), U2.2 (GND) |
| 5 | INT1 | IC1.P$6 (INT1) |
| 4 | INT2 | IC1.P$5 (INT2) |
| 6 | SCL_5.0V | Q1.3 (D), R3.1 |
| 7 | SDA_5.0V | Q2.3 (D), R4.2 |
