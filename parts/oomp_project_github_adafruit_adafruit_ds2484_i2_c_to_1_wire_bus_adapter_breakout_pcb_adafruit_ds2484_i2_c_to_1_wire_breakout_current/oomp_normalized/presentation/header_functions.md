# Adafruit DS2484 I2 C to 1 Wire Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + 1-Wire data

Exposes 1WIRE, GND, SCL, SDA, SLPZ, VCC · connects to IC1 DS248XR / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 1WIRE | IC1.5 (1WIRE), JP2.2 |
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.4 (GND), JP2.3 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.3 (SCL), R3.2 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.2 (SDA), R2.2 |
| 6 | SLPZ | IC1.1 (SLPZ), R4.2 |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), R2.1, R3.1, SJ1.2, SJ2.1 |
