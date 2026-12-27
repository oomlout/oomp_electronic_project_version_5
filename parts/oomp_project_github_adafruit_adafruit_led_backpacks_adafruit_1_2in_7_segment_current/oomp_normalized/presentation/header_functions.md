# Adafruit 1.2in 7 segment · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Display and pull-up supply

Pin 5 supplies R1/R2 separately from pin 4 VDD. Pins 1–3 carry SCL, SDA and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, U2.P$1 (VSS) |
| 5 | Net-(JP1-Pad5) | R1.1, R2.1 |
| 1 | SCL | R1.2, U2.P$26 (SCL) |
| 2 | SDA | R2.2, U2.P$27 (SDA) |
| 4 | VDD | C1.1, C2.1, C3.1, U2.P$28 (VDD) |
