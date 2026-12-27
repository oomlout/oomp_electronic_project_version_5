# Adafruit TPA2016 D2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Audio and I²C

Both differential pairs feed IC1 through C5–8. SCL/SDA and SHUTDOWN reach IC1 directly.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.1, C4.2, C9.2, FB2.1 (P$1), IC1.P$21 (THERMAL), IC1.P$8 (PGND) |
| 10 | I2C_VCC | R1.2, R2.2 |
| 7 | IN_L_N | C5.1 |
| 6 | IN_L_P | C6.1 |
| 4 | IN_R_N | C8.1 |
| 5 | IN_R_P | C7.1 |
| 8 | SCL | IC1.P$17 (SCL), R1.1 |
| 9 | SDA | IC1.P$19 (SDA), R2.1 |
| 3 | SHUTDOWN | IC1.P$18 (SDZ), R3.1 |
| 1 | VDD | C1.1, C4.1, C9.1, FB1.1 (P$1), IC1.P$11 (PVDDR), IC1.P$12 (PVDDR), IC1.P$4 (PVDDL), IC1.P$5 (PVDDL), R3.2 |
