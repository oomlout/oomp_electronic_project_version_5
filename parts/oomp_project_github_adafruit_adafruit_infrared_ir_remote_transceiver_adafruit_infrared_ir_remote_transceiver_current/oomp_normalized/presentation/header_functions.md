# Adafruit Infrared IR Remote Transceiver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · IR input and output

Connect IRIN and IROUT alongside VIN and ground.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, CONN1.1 (GND), CONN1.NC1 (MT), CONN1.NC2 (MT), D2.C, D3.C, O1.1 (GND), O1.2 (GND), Q1.2 (S), R5.1 |
| 2 | IRIN | CONN1.3 (SDA), O1.3 (OUT), SJ2.2 |
| 1 | IROUT | CONN1.4 (SCL), Q1.1 (G), R5.2, SJ3.2 |
| 4 | VIN | CONN1.2 (V+), R1.2, R4.1, R6.2, R7.2, SJ1.2 |
