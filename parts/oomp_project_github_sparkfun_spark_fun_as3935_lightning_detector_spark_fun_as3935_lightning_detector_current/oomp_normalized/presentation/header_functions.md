# Spark Fun AS3935 Lightning Detector · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access + SPI access

Exposes 3.3V, GND, INT, MISO, MOSI/SDA, SCLK/SCL, ~{CS} · connects to U1 AS3935 / R1 10k

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, JP4.2, R3.2, R4.2, R5.2, R6.2, R8.1, U1.5 (VDD), U1.6 (VREG) |
| 1 | GND | ADD0.2, ADD1.2, C1.2, C2.2, C3.2, JP1.2, JP5.1, L1.2, R7.1, U1.17 (GND_PAD), U1.2 (INN), U1.4 (GND) and 1 more in the pin evidence |
| 3 | INT | U1.10 (IRQ) |
| 6 | MISO | U1.12 (MISO) |
| 7 | MOSI/SDA | R1.1, U1.13 (MOSI/I2CD) |
| 5 | SCLK/SCL | R2.2, U1.11 (SCL/I2CL) |
| 4 | ~{CS} | JP1.1, R8.2, U1.8 (~{CS}) |
