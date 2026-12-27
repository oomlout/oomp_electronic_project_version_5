# Qwiic Open Log · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 SMD / J4 SMD

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.2, I2C0.2, J1.VCC, J2.2, J4.2, J5.2, J6.3, R2.2, R3.2, U2.18 (AVCC), U2.20 (AREF) and 2 more in the pin evidence |
| 1 | GND | ADR0.1, C1.2, C3.1, D1.C, D3.C, J1.GND, J2.1, J4.1, J5.6, J6.1, J6.2, Q1.2 and 3 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, R4.1, U2.28 (PC5(ADC5/SCL)) |
| 3 | SDA | J2.3, J4.3, R5.1, U2.27 (PC4(ADC4/SDA)) |

## J6 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, DTR, GND, RXI, TXO · connects to U2 ATMEGA328P / C2 0.1uF

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C3.2, I2C0.2, J1.VCC, J2.2, J3.2 (VCC), J4.2, J5.2, R2.2, R3.2, U2.18 (AVCC), U2.20 (AREF) and 2 more in the pin evidence |
| 6 | DTR | C2.2 |
| 1 | GND | ADR0.1, C1.2, C3.1, D1.C, D3.C, J1.GND, J2.1, J3.1 (GND), J4.1, J5.6, Q1.2, U2.21 (AGND) and 2 more in the pin evidence |
| 2 | GND | ADR0.1, C1.2, C3.1, D1.C, D3.C, J1.GND, J2.1, J3.1 (GND), J4.1, J5.6, Q1.2, U2.21 (AGND) and 2 more in the pin evidence |
| 4 | RXI | U2.30 (PD0(RXD)) |
| 5 | TXO | U2.31 (PD1(TXD)) |
