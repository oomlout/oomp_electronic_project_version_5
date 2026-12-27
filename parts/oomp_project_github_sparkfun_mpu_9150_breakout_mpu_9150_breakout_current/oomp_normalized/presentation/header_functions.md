# mpu 9150 breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes AD0, CLKIN, CLKOUT, ESC, ESD, FSYNC, GND and more · connects to U1 MPU-9150 / R2 10k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AD0 | SJ1.2, U1.9 (AD0) |
| 4 | CLKIN | SJ2**0.2, U1.1 (CLKIN) |
| 5 | CLKOUT | U1.22 (CLKOUT) |
| 6 | ESC | U1.7 (E_SCL) |
| 7 | ESD | U1.6 (E_SDA) |
| 2 | FSYNC | SJ3**0.2, U1.11 (FSYNC) |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, SJ1.3, SJ2**0.1, SJ3**0.1, U1.15 (GND), U1.17 (GND), U1.18 (GND) |
| 1 | INT | U1.12 (INT) |
| 8 | SCL | R2.1, U1.23 (SCL) |
| 9 | SDA | R1.1, U1.24 (SDA) |
| 10 | VCC | C1.1, C3.1, R1.2, R2.2, SJ1.1, U1.13 (VDD), U1.3 (VDD), U1.8 (VLOGIC) |
