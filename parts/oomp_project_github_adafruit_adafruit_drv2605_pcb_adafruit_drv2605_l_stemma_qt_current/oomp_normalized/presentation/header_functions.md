# Adafruit DRV2605 L STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, IN/TRIG, SCL, SDA, VCC · connects to U1 DRV2605LDGS / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, C4.1, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, U1.8 (GND) |
| 5 | IN/TRIG | U1.4 (IN/TRIG) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.8 (2), U1.2 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.6 (2), U1.3 (SDA) |
| 1 | VCC | C1.1, C3.1, C5.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), R3.5 (2), U1.10 (VDD), U1.5 (EN), U1.6 (VDD) |

## JP1 · Haptic drive OUT+

Access the OUT+ side of the DRV2605L output pair. JP3 carries OUT-.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT+ | TP1.P$1, TP3.P$1, U1.7 (OUT+) |

## JP3 · Haptic drive OUT-

Access the OUT- side of the DRV2605L output pair. JP1 carries OUT+.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT- | TP2.P$1, TP4.P$1, U1.9 (OUT-) |
