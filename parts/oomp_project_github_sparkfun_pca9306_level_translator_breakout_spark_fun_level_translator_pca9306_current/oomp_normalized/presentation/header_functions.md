# Spark Fun Level Translator PCA9306 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL1, SDA1, VREF1 · connects to U1 PCA9306 / R2 2.2k

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, J2.1, U1.P1 (GND) |
| 4 | SCL1 | R2.1, U1.P3 (SCL1) |
| 3 | SDA1 | R1.1, U1.P4 (SDA1) |
| 2 | VREF1 | R1.2, R2.2, U1.P2 (VREF1) |

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes EN, GND, SCL2, SDA2, VREF2 · connects to R4 2.2k / U1 PCA9306

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | EN | JP1.1 |
| 1 | GND | C1.2, J1.1, U1.P1 (GND) |
| 4 | SCL2 | R4.1, U1.P6 (SCL2) |
| 3 | SDA2 | R5.1, U1.P5 (SDA2) |
| 2 | VREF2 | JP1.3, R4.2, R5.2 |
