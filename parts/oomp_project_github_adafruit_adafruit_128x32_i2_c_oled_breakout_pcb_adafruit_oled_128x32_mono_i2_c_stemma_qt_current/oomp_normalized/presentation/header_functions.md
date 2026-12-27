# Adafruit OLED 128x32 Mono I2 C STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · OLED bus and reset

Pins 5 and 6 carry SCL and SDA through dual Q2. Pin 4 reaches D2, with APX803 on the panel side.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C6.2, C7.2, D1.A, IC5.3 (VCC), LCD1.5 (VBAT), LCD1.8 (VDD), Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1) and 2 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C6.1, C7.1, C8.1, C9.1, CONN4.1 (GND), IC5.1 (GND), LCD1.7 (VSS), R1.2, R2.1 and 1 more in the pin evidence |
| 4 | RESET | D2.C |
| 5 | SCL | CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 6 | SDA | CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
