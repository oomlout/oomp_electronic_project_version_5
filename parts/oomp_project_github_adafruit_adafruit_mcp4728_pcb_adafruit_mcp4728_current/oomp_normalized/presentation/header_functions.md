# Adafruit MCP4728 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · DAC control

SCL and SDA reach IC1. Pin 5 reaches LDAC and pin 6 reaches RDY.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, IC1.10 (VSS), JP2.1, R3.4 (1) |
| 6 | RDY | IC1.5 (RDY) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.2 (SCL), R3.7 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.3 (SDA), R3.6 (2) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.1 (VDD), JP2.6, R3.2 (1), R3.3 (1), R3.8 (2) |
| 5 | ~{LDAC} | IC1.4 (~{LDAC}), R3.5 (2) |

## JP2 · DAC outputs

Pins 2 through 5 take VOUTA to VOUTD. Pin 1 is ground and pin 6 VCC.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, IC1.10 (VSS), JP1.2, R3.4 (1) |
| 6 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.1 (VDD), JP1.1, R3.2 (1), R3.3 (1), R3.8 (2) |
| 2 | VOUTA | IC1.6 (VOUTA) |
| 3 | VOUTB | IC1.7 (VOUTB) |
| 4 | VOUTC | IC1.8 (VOUTC) |
| 5 | VOUTD | IC1.9 (VOUTD) |
