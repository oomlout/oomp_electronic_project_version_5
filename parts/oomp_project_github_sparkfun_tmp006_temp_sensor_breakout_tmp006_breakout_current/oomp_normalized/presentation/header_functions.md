# TMP006 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADR0, ADR1, GND, SCL, SDA, VCC, ~{DRDY} · connects to U1 TMP006 / R1 10k

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADR0 | R4.2, U1.C1 (ADR0) |
| 5 | ADR1 | R5.2, U1.B1 (ADR1) |
| 7 | GND | C1.2, R4.1, R5.1, U1.A1 (DGND), U1.A2 (AGND) |
| 2 | SCL | R1.1, U1.B3 (SCL) |
| 3 | SDA | R2.1, U1.C3 (SDA) |
| 1 | VCC | C1.1, R1.2, R2.2, R3.2, U1.A3 (V+) |
| 4 | ~{DRDY} | R3.1, U1.C2 (~{DRDY}) |
