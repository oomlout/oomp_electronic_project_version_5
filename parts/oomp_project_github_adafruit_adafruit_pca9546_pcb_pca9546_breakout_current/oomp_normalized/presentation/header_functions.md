# PCA9546 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Multiplexer I²C input

INPUTSCL and INPUTSDA carry the input bus alongside A0 through A2 and RESET.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | A0.1, R5.1, U2.1 (A0) |
| 7 | A1 | A1.1, R4.1, U2.2 (A1) |
| 8 | A2 | A2.2, R3.1, U2.13 (A2) |
| 2 | GND | C1.2, R3.2, R4.2, R5.2, U2.8 (GND) |
| 4 | INPUTSCL | SCLPU0.1, U2.14 (SCL) |
| 3 | INPUTSDA | SDAPU0.1, U2.15 (SDA) |
| 5 | RESET | R6.1, U2.3 (#RESET) |
| 1 | VCC | A0.2, A1.2, A2.1, C1.1, R1.2, R2.2, R6.2, U2.16 (VCC) |

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes 0SCL, 0SDA, 1SCL, 1SDA, 2SCL, 2SDA, 3SCL and more · connects to U2 PCA9546A TSSOP

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 0SCL | U2.5 (SCL0) |
| 8 | 0SDA | U2.4 (SDA0) |
| 5 | 1SCL | U2.7 (SCL1) |
| 6 | 1SDA | U2.6 (SDA1) |
| 3 | 2SCL | U2.10 (SCL2) |
| 4 | 2SDA | U2.9 (SDA2) |
| 1 | 3SCL | U2.12 (SCL3) |
| 2 | 3SDA | U2.11 (SDA3) |
