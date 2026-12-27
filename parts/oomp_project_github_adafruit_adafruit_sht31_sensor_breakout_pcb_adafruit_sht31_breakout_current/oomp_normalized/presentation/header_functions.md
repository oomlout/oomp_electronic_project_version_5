# Adafruit SHT31 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, ALERT, GND, RST, SCL, SDA, VDD · connects to U1 SHT31-DIS / R1 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADDR | R3.1, U1.2 (ADDR) |
| 7 | ALERT | U1.3 (ALERT) |
| 2 | GND | C1.2, R3.2, U1.7 (R(VSS)), U1.8 (VSS), U1.THERMAL (VSS) |
| 6 | RST | R4.2, U1.6 (NRESET) |
| 3 | SCL | R1.1, U1.4 (SCL) |
| 4 | SDA | R2.1, U1.1 (SDA) |
| 1 | VDD | C1.1, R1.2, R2.2, R4.1, U1.5 (VDD) |
