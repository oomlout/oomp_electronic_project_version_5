# Adafruit MCP9808 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes A0, A1, A2, ALERT, GND, SCL, SDA and more · connects to IC1 MCP9808-E/MS / R2 10K

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | IC1.7 (A0), R5.2 |
| 7 | A1 | IC1.6 (A1), R4.2 |
| 8 | A2 | IC1.5 (A2), R3.2 |
| 5 | ALERT | IC1.3 (ALERT) |
| 2 | GND | C1.2, IC1.4 (GND), R3.1, R4.1, R5.1 |
| 3 | SCL | IC1.2 (SCL), R2.1 |
| 4 | SDA | IC1.1 (SDA), R1.1 |
| 1 | VDD | C1.1, IC1.8 (VDD), R1.2, R2.2 |
