# Adafruit LPS3 X · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Sensor bus

Clock and data cross Q2. CS reaches D2. SDO/ADR and INT go directly to the sensor.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R1.1, R3.2 (1), R3.4 (1), R4.2, R5.2, U$2.1 (VDDIO), U$2.10 (VDD), U2.5 (OUT) |
| 7 | CS | D2.C |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, SJ1.2, U$2.3 (GND), U$2.8 (GND), U$2.9 (GND), U2.2 (GND) |
| 8 | INT | U$2.7 (INT_DRDY) |
| 4 | SCK/SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 6 | SDI/SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 5 | SDO/ADR | R4.1, SJ1.1, U$2.5 (SDO) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
