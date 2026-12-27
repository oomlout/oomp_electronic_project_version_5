# Qwiic LED Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · I2C and supply

SCL/SCK and SDA/COPI share programming pins. J6 adds the return data signal and reset.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, I2C0.2, J2.2, J4.2, J6.2, LED0.2, R1.2, U2.8 (VCC), VLED0.3 |
| 4 | GND | ADDR0.1, C1.2, C4.2, D0.P3 (GND), D1.P3 (GND), D2.P3 (GND), D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND) and 8 more in the pin evidence |
| 1 | SCL/SCK | J2.4, J4.4, J6.3, R6.1, U2.7 (PB2) |
| 2 | SDA/COPI | J2.3, J4.3, J6.4, R2.1, U2.5 (PB0) |

## J5 · LED data

Connect the LED data path · Exposes CO(10), DO(10), GND, VLED · connects to VLED0 JUMPER-SMT_3_1-NC_TRACE_SILK

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CO(10) | D9.P5 (CO) |
| 3 | DO(10) | D9.P6 (DO) |
| 4 | GND | ADDR0.1, C1.2, C4.2, D0.P3 (GND), D1.P3 (GND), D2.P3 (GND), D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND) and 8 more in the pin evidence |
| 1 | VLED | D0.P4 (VCC), D1.P4 (VCC), D2.P4 (VCC), D3.P4 (VCC), D4.P4 (VCC), D5.P4 (VCC), D6.P4 (VCC), D7.P4 (VCC), D8.P4 (VCC), D9.P4 (VCC), VLED0.2 |

## J1 · Supply input

Feed the input rail · Exposes GND, VIN

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/power`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | ADDR0.1, C1.2, C4.2, D0.P3 (GND), D1.P3 (GND), D2.P3 (GND), D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND) and 8 more in the pin evidence |
| 1 | VIN | C1.1, VLED0.1 |
