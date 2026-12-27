# Adafruit SHT31 D STEMMA QT Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, ALERT, GND, SCL, SDA, VCC, ~{RESET} · connects to U2 SHT3X / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ADDR | R5.8 (2), SJ1.2, U2.2 (ADDR) |
| 7 | ALERT | U2.3 (ALERT) |
| 2 | GND | C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R5.1, U2.7 (R(VSS)), U2.8 (VSS) and 1 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R5.6 (2), U2.4 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R5.7 (2), U2.1 (SDA) |
| 1 | VCC | C5.1, C6.1, CONN3.2 (V+), CONN4.2 (V+), R1.2, R5.2 (1), R5.3 (1), R5.5 (2), SJ1.1, U2.5 (VDD) |
| 6 | ~{RESET} | R5.4 (1), U2.6 (NRESET) |
