# Spark Fun Qwiic CO2 Sensor XENSIV PAS · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Review U2 AP3012 and surrounding power network.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, EN, GND, I2C_INT, SCL, SDA/TX · connects to U1 PASCO2V01BUMA1 / J1 QWIIC_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C7.1, C8.1, I2C0.2, J1.2, J2.2, L1.1, PWR0.2, R3.2, R7.2, U1.1 (3V3), U2.5 (VIN) |
| 2 | EN | R3.1, U2.4 (~{SHDN}) |
| 6 | GND | C1.2, C2.2, C4.-, C5.2, C6.2, C7.2, C8.2, D2.C, J1.1, J2.1, J3.2, J5.2 and 9 more in the pin evidence |
| 1 | I2C_INT | U1.7 (INT) |
| 3 | SCL | J1.4, J2.4, R4.1, U1.3 (SCL) |
| 4 | SDA/TX | J1.3, J2.3, J5.3, R5.1, U1.4 (SDA/TX) |

## J3 · CO₂ sensor PWM output

PWM_OUT carries the sensor signal alongside 12V and GND.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 12V | C2.1, C3.1, C4.+, C5.1, C6.1, D1.C, R1.2, U1.10 (12VIN) |
| 2 | GND | C1.2, C2.2, C4.-, C5.2, C6.2, C7.2, C8.2, D2.C, J1.1, J2.1, J4.6, J5.2 and 9 more in the pin evidence |
| 3 | PWM_OUT | U1.9 (PWM) |

## J5 · UART serial

Connect serial transmit and receive lines · Exposes GND, RX, SDA/TX · connects to U1 PASCO2V01BUMA1 / J1 QWIIC_RA

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C4.-, C5.2, C6.2, C7.2, C8.2, D2.C, J1.1, J2.1, J3.2, J4.6 and 9 more in the pin evidence |
| 1 | RX | U1.2 (RX) |
| 3 | SDA/TX | J1.3, J2.3, J4.4, R5.1, U1.4 (SDA/TX) |
