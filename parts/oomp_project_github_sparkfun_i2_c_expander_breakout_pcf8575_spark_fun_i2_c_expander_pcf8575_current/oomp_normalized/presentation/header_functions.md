# Spark Fun I2 C Expander PCF8575 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC · connects to U1 PCF8575C / R2 RESISTOR0402

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | SJ1.3, SJ2.3, SJ3.3, U1.12 (GND) |
| 2 | INT | R3.2, U1.1 (INT) |
| 3 | SCL | R2.1, U1.22 (SCL) |
| 4 | SDA | R1.1, U1.23 (SDA) |
| 5 | VCC | R1.2, R2.2, R3.1, SJ1.1, SJ2.1, SJ3.1, U1.24 (VCC) |

## JP3 · Expander port 0

The nets labelled PO0 through PO7 expose the first eight PCF8575 I/O lines.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | PO0 | U1.4 (PO0) |
| 7 | PO1 | U1.5 (PO1) |
| 6 | PO2 | U1.6 (PO2) |
| 5 | PO3 | U1.7 (PO3) |
| 4 | PO4 | U1.8 (PO4) |
| 3 | PO5 | U1.9 (PO5) |
| 2 | PO6 | U1.10 (PO6) |
| 1 | PO7 | U1.11 (PO7) |

## JP4 · Digital I/O

Connect external digital inputs or outputs · Exposes P10, P11, P12, P13, P14, P15, P16 and more · connects to U1 PCF8575C

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | P10 | U1.13 (P10) |
| 7 | P11 | U1.14 (P11) |
| 6 | P12 | U1.15 (P12) |
| 5 | P13 | U1.16 (P13) |
| 4 | P14 | U1.17 (P14) |
| 3 | P15 | U1.18 (P15) |
| 2 | P16 | U1.19 (P16) |
| 1 | P17 | U1.20 (P17) |
