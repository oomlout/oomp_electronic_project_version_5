# Spark Fun Watershed Monitor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · I2C and power

3.3V to U1. ESP_IO21/SDA to U1. ESP_IO22/SCL to U1. GND to ICM_ADR0.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.2, C3.1, C24.1, D2.A, I2C0.2, J3.2, J7.7, J9.7, L1.P$2 (2), Q7.2 (S), Q10.2 (S), R5.2 and 4 more in the pin evidence |
| 2 | ESP_IO21/SDA | J3.3, Q8.3 (D), R12.1, U1.33 (SDA/IO21) |
| 1 | ESP_IO22/SCL | J3.4, Q9.3 (D), R11.1, U1.36 (SCL/IO22) |
| 4 | GND | BME_ADR0.1, BOOT0.1, BOOT0.2 (1), C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 73 more in the pin evidence |

## J11 · Supply rails

5V to U3. GND to ICM_ADR0.

[Highlight B76](functional_blocks.html#B76) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C4.1, D1.A, D5.C, Q1.1 (G), R3.2, R7.2, U3.4 (VIN) |
| 2 | GND | BME_ADR0.1, BOOT0.1, BOOT0.2 (1), C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 73 more in the pin evidence |

## J6 · Battery leads

GND to ICM_ADR0. V_BATT to U3.

[Highlight B77](functional_blocks.html#B77) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BME_ADR0.1, BOOT0.1, BOOT0.2 (1), C1.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 73 more in the pin evidence |
| 1 | V_BATT | C5.1, J2.2 (+), Q1.3 (D), R25.2, U3.3 (VBAT) |
