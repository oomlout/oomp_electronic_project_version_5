# Adafruit BNO055 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control and status

Use the control or status pins · Exposes I2CADDR_3V, INT_3V, PS0_3V, PS1_3V · connects to U$2 BNO055

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | I2CADDR_3V | R5.1, U$2.17 (COM3/I2C_ADDR) |
| 3 | INT_3V | U$2.14 (INT) |
| 1 | PS0_3V | R3.1, U$2.6 (PS0) |
| 2 | PS1_3V | R4.1, U$2.5 (PS1) |

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, 5.0V, GND, RST_5V, SCL_5V, SDA_5V · connects to Q2 BSS138 / R9 10K

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.2, C6.1, Q1.1 (G), Q2.1 (G), R6.2, R7.2, R10.2, U$2.28 (VDDIO), U$2.3 (VDD), U$2.4 (NBOOT_LOAD_PIN), U1.5 (OUT) |
| 1 | 5.0V | C5.1, R8.2, R9.2, U1.1 (IN), U1.3 (EN) |
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.2, C6.2, R3.2, R4.2, R5.2, U$2.10 (PIN10(GND)), U$2.15 (PIN15(GND)), U$2.16 (PIN16(GND)) and 4 more in the pin evidence |
| 6 | RST_5V | D1.C |
| 5 | SCL_5V | Q2.3 (D), R9.1 |
| 4 | SDA_5V | Q1.3 (D), R8.1 |
