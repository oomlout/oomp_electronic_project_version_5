# Spark Fun DC DC Converter Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## OUT0 · Converter output and trim

VOUT and GND provide output access. TRIM exposes the adjustment line.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.-, C2.-, C3.2, IN0.4, Q1.2 (S), U1.3 (GND1), U1.7 (GND2) |
| 1 | TRIM | U1.6 (TRIM) |
| 3 | VOUT | C1.+, C3.1, R2.2, U1.4 (VOUT), U1.5 (SENSE) |

## IN0 · Power and control

Connect supply rails and control signals · Exposes GND, ON/OFF, PGOOD, SEQ, VIN · connects to U1 DC-DC_CONVERTER / Q1 MOSFET-NCHANNELSMD

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.-, C2.-, C3.2, OUT0.2, Q1.2 (S), U1.3 (GND1), U1.7 (GND2) |
| 3 | ON/OFF | Q1.1 (G) |
| 1 | PGOOD | R2.1, U1.10 (PGOOD) |
| 2 | SEQ | U1.9 (SEQ) |
| 5 | VIN | C2.+, R1.2, U1.2 (VIN) |
