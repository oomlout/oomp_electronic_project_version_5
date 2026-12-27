# Adafruit PA1010 D Mini GPS · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VCC, ~{RESET} · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, D1.A, FB1.2 (P$2), Q2.2 (G), Q2.5 (G), R1.4 (1), R3.2 (1), R3.4 (1), X1.10 (VCC) |
| 3 | GND | B1.-, C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), JP2.1, R1.1, R1.2 (1), R1.3 (1), U2.2 (GND), X1.7 (GND) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), JP2.3, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
| 6 | ~{RESET} | X1.6 (~{RESET}) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 1PPS, GND, RXI, TXO, VCC, WAKEUP · connects to X1 GPS_PA1010D

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 1PPS | D3.A, X1.3 (PPS) |
| 1 | GND | B1.-, C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), JP1.3, R1.1, R1.2 (1), R1.3 (1), U2.2 (GND), X1.7 (GND) |
| 4 | RXI | D2.C |
| 5 | TXO | X1.4 (TX) |
| 3 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
| 6 | WAKEUP | X1.8 (WAKEUP) |
