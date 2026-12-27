# Adafruit BNO055 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, RESET, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C8.1, C9.1, Q3.2 (G), Q3.5 (G), R1.1, R1.4 (1), R3.1, R4.1, SJ1.2, U$2.28 (VDDIO), U$2.3 (VDD), U$2.4 (NBOOT_LOAD_PIN) and 2 more in the pin evidence |
| 3 | GND | C1.1, C2.1, C3.1, C7.2, C8.2, C9.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 11 more in the pin evidence |
| 6 | RESET | D1.C |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.6 (D), R1.7 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.3 (D), R1.6 (2) |
| 1 | VCC | C7.1, CONN3.2 (V+), CONN4.2 (V+), R1.2 (1), R1.3 (1), U2.1 (IN), U2.3 (EN) |

## JP2 · Control and status

Use the control or status pins · Exposes I2CADDR_3V, INT_3V, PS0_3V, PS1_3V · connects to U$2 BNO055

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | I2CADDR_3V | R3.7 (2), SJ1.1, U$2.17 (COM3/I2C_ADDR) |
| 1 | INT_3V | U$2.14 (INT) |
| 3 | PS0_3V | R3.3 (1), U$2.6 (PS0) |
| 4 | PS1_3V | R3.4 (1), U$2.5 (PS1) |
