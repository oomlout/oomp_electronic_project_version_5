# Adafruit DAC7578 P Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · DAC control

SCL and SDA reach X1 with LDAC and CLR on pins 5 and 6.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP2.10 and 2 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.4 (1), X1.16 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.3 (1), X1.15 (SDA) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), FB1.2 (P$2), R1.2, R3.1, R3.5 (2), R3.6 (2), R3.7 (2), SJ3.1, X1.3 (AVDD) |
| 6 | ~{CLR} | R1.1, X1.9 (~{CLR}) |
| 5 | ~{LDAC} | R3.8 (2), X1.1 (~{LDAC}) |

## JP2 · DAC outputs

Pin 1 reaches VREFIN. VOUTA to VOUTH occupy pins 2 to 9. Pin 10 is GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2 and 2 more in the pin evidence |
| 2 | VOUTA | X1.4 (VOUTA) |
| 3 | VOUTB | X1.13 (VOUTB) |
| 4 | VOUTC | X1.5 (VOUTC) |
| 5 | VOUTD | X1.12 (VOUTD) |
| 6 | VOUTE | X1.6 (VOUTE) |
| 7 | VOUTF | X1.11 (VOUTF) |
| 8 | VOUTG | X1.7 (VOUTG) |
| 9 | VOUTH | X1.10 (VOUTH) |
| 1 | VREFIN | C3.1, C4.1, SJ1.1, X1.8 (VREFIN) |
