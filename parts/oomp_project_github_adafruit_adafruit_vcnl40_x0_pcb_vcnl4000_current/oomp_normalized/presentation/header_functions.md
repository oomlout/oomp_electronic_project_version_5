# VCNL4000 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VCC · connects to U1 VCNL4000-GS08 / R2 10K

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1 (P$1), C3.1 (P$1), R1.2, R2.2, U1.7 (VDD), U2.5 (OUT) |
| 4 | GND | C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), C4.2 (P$2), C6.2 (P$2), U1.12 (GND2), U1.6 (GND1), U2.2 (GND) |
| 2 | SCL | R2.1, U1.5 (SCL) |
| 3 | SDA | R1.1, U1.4 (SDA) |
| 5 | VCC | C2.1 (P$1), C4.1 (P$1), C6.1 (P$1), U1.1 (IR_A), U2.1 (IN), U2.3 (EN) |
