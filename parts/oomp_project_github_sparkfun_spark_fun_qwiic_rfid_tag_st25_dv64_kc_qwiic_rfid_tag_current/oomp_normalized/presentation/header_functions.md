# Qwiic RFID Tag · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VEH, ~{GPO} · connects to U1 ST25DV64KC / J1 Qwiic

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J1.2, J2.2, JP1.2, JP2.2, R3.2, U1.8 (VDD) |
| 1 | GND | C1.2, J1.1, J2.1, JP3.1, U1.4 (VSS) |
| 4 | SCL | J1.4, J2.4, R2.1, U1.6 (SCL) |
| 3 | SDA | J1.3, J2.3, R1.1, U1.5 (SDA) |
| 6 | VEH | U1.1 (VEH) |
| 5 | ~{GPO} | R4.1, U1.7 (~{GPO}) |
