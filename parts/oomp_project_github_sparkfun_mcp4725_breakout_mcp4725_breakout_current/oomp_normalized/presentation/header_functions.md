# MCP4725 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · DAC output

VOUT comes from U1 VOUT on the MCP4725. GND provides the reference.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, JP5.4, R3.1, U1.2 (VSS) |
| 2 | VOUT | U1.1 (VOUT) |

## JP5 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to R1 4.7k / R2 4.7k

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, JP6.1, R3.1, U1.2 (VSS) |
| 1 | SCL | R1.1, U1.5 (SCL) |
| 2 | SDA | R2.1, U1.4 (SDA) |
| 3 | VCC | C1.1, SJ1.2, SJ2.1, U1.3 (VDD) |
