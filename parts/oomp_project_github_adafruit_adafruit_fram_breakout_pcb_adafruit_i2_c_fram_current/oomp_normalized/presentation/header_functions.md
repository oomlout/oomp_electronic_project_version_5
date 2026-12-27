# Adafruit I2 C FRAM · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes A0, A1, A2, GND, SCL, SDA, VCC and more · connects to U1 MB85RC256VPF-G-JNERE2 / R1 10K

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U1.1 (A0) |
| 2 | A1 | U1.2 (A1) |
| 3 | A2 | U1.3 (A2) |
| 7 | GND | C1.2, U1.4 (GND) |
| 5 | SCL | R1.1, U1.6 (SCL) |
| 4 | SDA | R2.1, U1.5 (SDA) |
| 8 | VCC | C1.1, R1.2, R2.2, U1.8 (VCC) |
| 6 | WP | U1.7 (WP) |
