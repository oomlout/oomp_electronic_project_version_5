# Adafruit MPL115 A2 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, RESET, SCL, SDA, SHDN, VDD · connects to U1 MPL115A2T1 / R3 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2 (P$2), C2.2 (P$2), U1.P$3 (GND) |
| 5 | RESET | R3.1, U1.P$5 (RST) |
| 3 | SCL | R1.1, U1.P$8 (SCL) |
| 4 | SDA | R2.1, U1.P$7 (SDA) |
| 6 | SHDN | R4.1, U1.P$4 (SHDN) |
| 1 | VDD | C2.1 (P$1), R1.2, R2.2, R3.2, R4.2, U1.P$1 (VDD) |
