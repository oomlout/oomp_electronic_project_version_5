# Adafruit LSM303 AGR · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C and control

SCL and SDA cross Q2. INTM_3V reaches the magnetometer.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), R5.1, R5.5 (2), R5.6 (2), U$2.10 (VDDIO), U$2.9 (VDD), U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, U$2.6 (GND), U$2.8 (GND), U2.2 (GND) |
| 6 | INTM_3V | U$2.7 (INTMAG/DRDY) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP3 · Control contacts

CS_ACCEL and CS_MAG share the row with both acceleration interrupts.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CS_ACCEL | R5.4 (1), U$2.2 (CS_ACCEL) |
| 1 | CS_MAG | R5.3 (1), U$2.3 (CS_MAG) |
| 3 | INT1A_3V | U$2.12 (INT1_ACCEL) |
| 4 | INT2A_3V | U$2.11 (INT2_ACCEL) |
