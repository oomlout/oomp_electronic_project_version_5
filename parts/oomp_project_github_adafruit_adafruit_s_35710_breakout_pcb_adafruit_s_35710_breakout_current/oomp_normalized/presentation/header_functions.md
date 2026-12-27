# Adafruit S 35710 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Timer control

SCL and SDA reach IC1. RESET goes directly to IC1. SW1 changes the OUT path.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.4 (VSS), Q2.2 (S), R1.2 |
| 5 | OUT | D2.C, Q2.3 (D), SW1.A (O) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.7 (SCL), R3.7 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.6 (SDA), R3.6 (2) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.8 (VDD), R2.2, R3.5 (2), R4.2, SJ2.1, SJ3.2 |
| 6 | ~{RESET} | IC1.1 (~{RESET}), R3.4 (1) |
