# Spark Fun Tri Axis Accel Breakout H3 LIS331 DL · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Control and status

Use the control or status pins · Exposes CS, INT1, INT2, SA0 · connects to U1 H3LIS331DL

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS | JP3.1, R1.2, U1.8 (CS) |
| 1 | INT1 | U1.11 (INT1) |
| 2 | INT2 | U1.9 (INT2) |
| 3 | SA0 | JP2.2, R4.1, U1.7 (SA0/SDO) |

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to U1 H3LIS331DL / R3 4.7k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.+, C2.1, JP1.2, JP3.2, R4.2, U1.1 (VDDIO), U1.14 (VDD), U1.15 (VDDR) |
| 1 | GND | C1.-, C2.2, JP2.1, R1.1, U1.10 (GNDR), U1.12 (GND), U1.13 (GND), U1.16 (GND), U1.5 (GND) |
| 4 | SCL | R3.2, U1.4 (SCL/SPC) |
| 3 | SDA | R2.2, U1.6 (SDA/SDI) |
