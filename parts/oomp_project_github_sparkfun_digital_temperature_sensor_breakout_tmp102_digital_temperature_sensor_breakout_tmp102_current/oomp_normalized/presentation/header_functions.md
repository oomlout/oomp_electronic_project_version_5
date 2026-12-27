# Digital Temperature Sensor Breakout TMP102 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADD0, ALERT, GND, SCL, SDA, VCC · connects to U1 TMP1021:1 / R2 1K

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADD0 | JP2.2, U1.4 (ADD0) |
| 5 | ALERT | R3.1, U1.3 (ALERT) |
| 2 | GND | C1.2, JP2.3, U1.2 (GND) |
| 4 | SCL | R2.1, U1.1 (SCL) |
| 3 | SDA | R1.1, U1.6 (SDA) |
| 1 | VCC | C1.1, JP2.1, R1.2, R2.2, R3.2, U1.5 (VCC) |
