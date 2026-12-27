# Adafruit MCP4725 Original · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes A0, GND, SCL, SDA, VDD, VOUT · connects to R1 10K / R2 10K

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R3.2, U1.6 (A0) |
| 2 | GND | C1.2 (P$2), R3.1, U1.2 (GND) |
| 3 | SCL | R1.1, U1.5 (SCL) |
| 4 | SDA | R2.1, U1.4 (SDA) |
| 1 | VDD | C1.1 (P$1), R1.2, R2.2, U1.3 (VDD) |
| 6 | VOUT | U1.1 (VOUT) |
