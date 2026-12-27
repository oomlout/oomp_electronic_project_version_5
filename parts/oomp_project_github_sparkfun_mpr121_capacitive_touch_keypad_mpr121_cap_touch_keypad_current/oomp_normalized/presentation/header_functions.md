# MPR121 Cap Touch Keypad · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP9 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC, ~{IRQ} · connects to IC1 MPR121

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, IC1.6 (VSS), R1.1, SJ1.1 |
| 3 | SCL | IC1.2 (SCL) |
| 2 | SDA | IC1.3 (SDA) |
| 5 | VCC | C2.1, IC1.20 (VDD), R2.2 |
| 4 | ~{IRQ} | IC1.1 (~{IRQ}) |
