# TMP006 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR0, ADDR1, DRDY, GND, SCL, SDA, VCC · connects to U1 TMP006AIYZFR / R1 10K

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | ADDR0 | R5.2, U1.C1 (ADDR0) |
| 6 | ADDR1 | R4.2, U1.B1 (ADDR1) |
| 5 | DRDY | R3.1, U1.C2 (#DRDY) |
| 2 | GND | C1.2 (P$2), R4.1, R5.1, U1.A1 (DGND), U1.A2 (AGND) |
| 4 | SCL | R1.1, U1.B3 (SCL) |
| 3 | SDA | R2.1, U1.C3 (SDA) |
| 1 | VCC | C1.1 (P$1), R1.2, R2.2, R3.2, U1.A3 (VCC) |
