# Adafruit ATECC608 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Secure element

SCL and SDA reach ECC1 and both QT sockets with VCC and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), ECC1.4 (GND), R3.2 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), ECC1.6 (SCL), R5.1 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), ECC1.5 (SDA), R4.1 |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), D1.A, ECC1.8 (VCC), R4.2, R5.2 |
