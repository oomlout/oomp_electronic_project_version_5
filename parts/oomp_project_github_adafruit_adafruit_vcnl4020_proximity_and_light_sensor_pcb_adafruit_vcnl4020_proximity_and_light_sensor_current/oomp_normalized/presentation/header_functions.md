# Adafruit VCNL4020 Proximity and Light Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to U1 VCNL4020-GS08 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, D1.A, U1.5 (VDD), U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), R3.8 (2) and 3 more in the pin evidence |
| 6 | INT | R3.4 (1), U1.3 (INT) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.7 (2), U1.4 (SCL) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.6 (2), U1.2 (SDA) |
| 1 | VCC | C2.1, C4.1, C5.1, CONN3.2 (V+), CONN4.2 (V+), R3.2 (1), R3.3 (1), R3.5 (2), U1.1 (IR-ANODE), U2.1 (IN), U2.3 (EN) |

## JP2 · IR cathode

CATH goes to U1 pin 10, labelled IR-CATHODE.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CATH | U1.10 (IR-CATHODE) |
