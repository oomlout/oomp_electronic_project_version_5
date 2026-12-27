# Adafruit 1.3in 128x64 OLED STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Selectable OLED bus

SCL and SDA also reach both QT ports. Q2 feeds D0/D1. Check SJ1 and SJ2 for I²C and SJ3 for DC/SA0. CS and RST use diodes.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C1.1, C3.1, C15.2, C17.2, D1.A, IC5.3 (VCC), Q2.2 (G), Q2.5 (G), R2.5 (2), R2.6 (2), R2.7 (2), R3.2 (1) and 5 more in the pin evidence |
| 5 | CS_5.0V | D3.C |
| 3 | DC/SA0_5.0V | D5.C |
| 8 | GND | C1.2, C2.2, C3.2, C14.1, C15.1, C16.1, C17.1, CONN1.1 (GND), CONN4.1 (GND), IC5.1 (GND), R1.2, R2.1 and 9 more in the pin evidence |
| 4 | RST_5.0V | D4.C |
| 2 | SCL | CONN1.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 1 | SDA | CONN1.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 7 | VCC | C2.1, CONN1.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
