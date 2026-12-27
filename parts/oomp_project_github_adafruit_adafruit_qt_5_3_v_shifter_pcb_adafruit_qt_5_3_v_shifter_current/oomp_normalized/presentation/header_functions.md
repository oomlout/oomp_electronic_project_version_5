# Adafruit QT 5 3 V Shifter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · VCC side

SCL and SDA run on the VCC side of Q2. Pins 1 and 2 expose VCC and 3.3V.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, CONN4.2 (V+), JP3.2, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), SJ1.2, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP3.3, U2.2 (GND) |
| 4 | SCL | CONN3.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), JP3.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP3 · 3.3V side

SCL and SDA run on the 3.3V side of Q2. Pins 1 and 2 expose VCC and 3.3V.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, CONN4.2 (V+), JP2.2, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), SJ1.2, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP2.3, U2.2 (GND) |
| 4 | SCL_3V | CONN4.4 (SCL), Q2.1 (S), R3.7 (2) |
| 5 | SDA_3V | CONN4.3 (SDA), Q2.4 (S), R3.5 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), JP2.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
