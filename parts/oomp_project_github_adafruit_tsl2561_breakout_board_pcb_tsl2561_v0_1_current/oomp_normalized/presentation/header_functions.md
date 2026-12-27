# TSL2561 v0.1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, GND, INT, SCL, SDA, VCC · connects to U1 TSL2561 / R2 10K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ADDR | U1.ADR (ADDRSEL) |
| 1 | GND | C1.2, U1.VSS (GND) |
| 3 | INT | U1.INT |
| 4 | SCL | R2.1, U1.CLK (SCL) |
| 5 | SDA | R1.1, U1.DATA (SDA) |
| 6 | VCC | C1.1, R1.2, R2.2, U1.VDD (3.3V) |
