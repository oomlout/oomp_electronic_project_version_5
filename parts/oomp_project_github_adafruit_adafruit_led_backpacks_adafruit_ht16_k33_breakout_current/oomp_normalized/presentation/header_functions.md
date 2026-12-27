# Adafruit HT16 K33 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C and matrix rows

SCL, SDA and VDD reach U2. ANOD3–10 and A0–2 expose rows 3–10 and 2–0.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | A0 | A0.2, U2.P$23 (ROW2/A0) |
| 10 | A1 | A1.2, U2.P$24 (ROW1/A1) |
| 11 | A2 | A2.2, U2.P$25 (ROW0/A2) |
| 8 | ANOD3 | U2.P$22 (ROW3/K1) |
| 7 | ANOD4 | U2.P$21 (ROW4/K2) |
| 6 | ANOD5 | U2.P$20 (ROW5/K3) |
| 5 | ANOD6 | U2.P$19 (ROW6/K4) |
| 4 | ANOD7 | U2.P$18 (ROW7/K5) |
| 3 | ANOD8 | U2.P$17 (ROW8/K6) |
| 2 | ANOD9 | U2.P$16 (ROW9/K7) |
| 1 | ANOD10 | U2.P$15 (ROW10/K8) |
| 12 | SCL | R1.2, U2.P$26 (SCL) |
| 13 | SDA | R2.2, U2.P$27 (SDA) |
| 14 | VDD | C1.1, R1.1, R2.1, U2.P$28 (VDD) |

## JP2 · Matrix outputs

Pins 2–9 expose CATH0–7 from COM0–7. Pins 10–14 expose ANOD15–11. Pin 1 is ground.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | ANOD11 | U2.P$14 (ROW11/K9) |
| 13 | ANOD12 | U2.P$13 (ROW12/K10) |
| 12 | ANOD13 | U2.P$12 (ROW13/K11) |
| 11 | ANOD14 | U2.P$11 (ROW14/K12) |
| 10 | ANOD15 | U2.P$10 (ROW15/K13/INT) |
| 2 | CATH0 | D1.A, U2.P$2 (COM0/AD) |
| 3 | CATH1 | U2.P$3 (COM1/KS0) |
| 4 | CATH2 | U2.P$4 (COM2/KS1) |
| 5 | CATH3 | U2.P$5 (COM3/KS2) |
| 6 | CATH4 | U2.P$6 (COM4) |
| 7 | CATH5 | U2.P$7 (COM5) |
| 8 | CATH6 | U2.P$8 (COM6) |
| 9 | CATH7 | U2.P$9 (COM7) |
| 1 | GND | C1.2, U2.P$1 (VSS) |
