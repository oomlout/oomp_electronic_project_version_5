# ESP32 BLDC Motor Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Sensor I/O

ESP_21 and ESP_22 share SDA and SCL with J7. TP_A0 and TP_A1 are analog access.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | ESP_12/GPIO1 | U3.14 (POCI2/IOA12) |
| 7 | ESP_15/GPIO4 | U3.23 (CS2/IOA15) |
| 3 | ESP_21/TP_SDA | J7.3, R27.1, U3.33 (SDA/IO21), U8.6 (SDA) |
| 2 | ESP_22/TP_SCL | J7.4, R26.1, U3.36 (SCL/IO22), U8.1 (SCL) |
| 6 | ESP_25/TP_A1 | U3.10 (DAC1/IOA25) |
| 5 | ESP_26/TP_A0 | U3.11 (DAC2/IOA26) |
| 4 | ESP_27/GPIO2 | U3.12 (IOA27) |
| 1 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.-, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 76 more in the pin evidence |

## J5 · Motor control

MOTOR_EN, CURR_SENSE and INT_MAG accompany AUX1, AUX2 and reset. Check QPWR and LED sharing.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ESP_0/QPWR | Q2.6 (C), S1.1, S1.2, U3.25 (IOA0) |
| 6 | ESP_2/RGB_DI | STAT0.DI, TP1.1, U3.24 (IOA2) |
| 5 | ESP_4/~{INT_MAG} | R28.1, U3.26 (IOA4), U8.5 (~{INT}) |
| 8 | ESP_13/AUX2 | S4.1, S4.2, U3.16 (PICO2/IOA13) |
| 7 | ESP_14/AUX1 | S3.1, S3.2, U3.13 (SCK2/IOA14) |
| 4 | ESP_32/CURR_SENSE | R21.2, TP9.1, U3.8 (XTAL_P/IOA32), U9.1 (OUT) |
| 1 | MOTOR_EN | U6.P$2 (EN) |
| 3 | ~{RESET} | Q2.4 (E), R16.1, S2.1, S2.2, U3.3 (EN) |

## J2 · Supply rails

3.3V to U10. GND to U1.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C4.1, C9.1, C17.1, C22.1, C23.1, C24.1, C25.1, C26.1, I2C0.2, INT0.2 and 15 more in the pin evidence |
| 1 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, C7.-, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 76 more in the pin evidence |
