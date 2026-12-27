# VCNL4010 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to U1 VCNL4010 / R2 10K

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C3.1, U1.7 (VDD), U2.5 (OUT) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, U1.12 (GND1), U1.13 (GND2), U2.2 (GND) |
| 1 | INT | U1.6 (INT) |
| 3 | SCL | R2.1, U1.5 (SCL) |
| 2 | SDA | R1.1, U1.4 (SDA) |
| 6 | VCC | C2.1, C4.1, C6.1, R1.2, R2.2, U1.1 (IR_A), U2.1 (IN), U2.3 (EN) |
