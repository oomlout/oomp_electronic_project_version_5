# Adafruit min8x8 backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · I²C display

SCL and SDA reach the HT16K33 with 10k pulls to VDD. Pins 3 and 4 carry GND and VDD.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, U1.P$1 (VSS) |
| 1 | SCL | R1.2, U1.P$22 (SCL) |
| 2 | SDA | R2.2, U1.P$23 (SDA) |
| 4 | VDD | C1.1, R1.1, R2.1, U1.P$24 (VDD) |
