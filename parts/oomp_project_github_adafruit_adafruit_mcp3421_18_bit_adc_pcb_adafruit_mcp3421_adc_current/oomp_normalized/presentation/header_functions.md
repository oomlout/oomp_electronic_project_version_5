# Adafruit MCP3421 ADC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · ADC and inputs

SCL and SDA reach U$9. VIN+ and VIN- go directly to its differential input.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R1.1, R1.8 (2), U$9.2 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R1.3 (1), U$9.3 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R1.2 (1), U$9.4 (SDA) |
| 1 | VCC | C3.1, CONN3.2 (V+), CONN4.2 (V+), FB1.2 (P$2), R1.4 (1), R1.6 (2), R1.7 (2) |
| 5 | VIN+ | U$9.1 (VIN+), X1.1 |
| 6 | VIN- | U$9.6 (VIN-), X1.2 |
