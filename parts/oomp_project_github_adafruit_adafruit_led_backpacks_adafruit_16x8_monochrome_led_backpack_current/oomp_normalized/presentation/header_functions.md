# Adafruit 16x8 Monochrome LED Backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · Matrix I²C

SCL and SDA reach U2 pads 26 and 27. VDD and GND supply the driver.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, U2.P$1 (VSS) |
| 1 | SCL | R1.2, U2.P$26 (SCL) |
| 2 | SDA | R2.2, U2.P$27 (SDA) |
| 4 | VDD | C1.1, C2.1, C3.1, R1.1, R2.1, U2.P$28 (VDD) |
