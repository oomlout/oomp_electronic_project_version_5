# ludus Proto Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino motor controls

AIN1, AIN2, BIN1 and BIN2 set direction alongside PWMA and PWMB.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | JP20.2, JP22.2 |
| A0 | A0 | JP14.3 |
| A1 | A1 | JP15.3 |
| A2 | A2 | JP16.3 |
| A3 | A3 | JP17.3 |
| A4 | A4 | JP18.3, SJ3.3 |
| A5 | A5 | JP19.3, SJ4.3 |
| D4 | AIN1 | JP4.3, TP1.P$1 (1), U2.21 (AIN1) |
| D5 | AIN2 | JP5.3, TP2.P$1 (1), U2.22 (AIN2) |
| D7 | BIN1 | JP7.3, TP4.P$1 (1), U2.17 (BIN1) |
| D8 | BIN2 | JP8.3, TP5.P$1 (1), U2.16 (BIN2) |
| RX | D0 | JP0.3 |
| TX | D1 | JP1.3 |
| D2 | D2 | JP2.3 |
| D9 | D9 | JP9.3 |
| D10 | D10 | JP10.3 |
| D11 | D11 | JP11.3 |
| D12 | D12 | JP12.3 |
| D13 | D13 | JP13.3, LED5.A, TP7.P$1 (1) |
| GND@0 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 22 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 22 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 22 more in the pin evidence |
| D3 | PWMA | JP3.3, TP3.P$1 (1), U2.23 (PWMA) |
| D6 | PWMB | JP6.3, TP6.P$1 (1), U2.15 (PWMB) |
| RES | RESET | S4.3, S4.4, TP8.P$1 (1) |
| SCL | SCL | SJ4.1 |
| SDA | SDA | SJ3.1 |
| 5V | VCC | F2.1, TP10.P$1 (1) |
| VIN | VIN | F1.1, TP9.P$1 (1) |
| AREF | unconnected-(U1-PadAREF) | — |
| IOREF | unconnected-(U1-PadIOREF) | — |

## JP14 · Host A0

A0 shares this row with ground and the S1 selected supply.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A0 | U1.A0 |
| 2 | ANALOG_PWR_RAIL | JP15.2, JP16.2, JP17.2, JP18.2, JP19.2, S1.2 (P) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |

## JP15 · Host A1

A1 shares this row with ground and the S1 selected supply.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A1 | U1.A1 |
| 2 | ANALOG_PWR_RAIL | JP14.2, JP16.2, JP17.2, JP18.2, JP19.2, S1.2 (P) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |

## JP16 · Host A2

A2 shares this row with ground and the S1 selected supply.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A2 | U1.A2 |
| 2 | ANALOG_PWR_RAIL | JP14.2, JP15.2, JP17.2, JP18.2, JP19.2, S1.2 (P) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |

## JP17 · Host A3

A3 shares this row with ground and the S1 selected supply.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A3 | U1.A3 |
| 2 | ANALOG_PWR_RAIL | JP14.2, JP15.2, JP16.2, JP18.2, JP19.2, S1.2 (P) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |

## JP18 · Host A4

A4 shares this row with ground and the S1 selected supply.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A4 | SJ3.3, U1.A4 |
| 2 | ANALOG_PWR_RAIL | JP14.2, JP15.2, JP16.2, JP17.2, JP19.2, S1.2 (P) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |

## JP19 · Host A5

A5 shares this row with ground and the S1 selected supply.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A5 | SJ4.3, U1.A5 |
| 2 | ANALOG_PWR_RAIL | JP14.2, JP15.2, JP16.2, JP17.2, JP18.2, S1.2 (P) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |

## JP0 · Host D0

D0 shares this row with ground and the S2 selected supply.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D0 | U1.RX |
| 1 | GND | C1.2, C2.2, C4.C (-), JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP1 · Host D1

D1 shares this row with ground and the S2 selected supply.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D1 | U1.TX |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP10 · Host D10

D10 shares this row with ground and the S2 selected supply.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D10 | U1.D10 (*D10) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP11 · Host D11

D11 shares this row with ground and the S2 selected supply.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D11 | U1.D11 (*D11) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP12.2 and 2 more in the pin evidence |

## JP12 · Host D12

D12 shares this row with ground and the S2 selected supply.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D12 | U1.D12 |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 2 more in the pin evidence |

## JP13 · Host D13

D13 shares this row with ground and the S2 selected supply.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D13 | LED5.A, TP7.P$1 (1), U1.D13 |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2 and 2 more in the pin evidence |

## JP2 · Host D2

D2 shares this row with ground and the S2 selected supply.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | U1.D2 |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP3 · Host PWMA

PWMA shares this row with ground and the S2 selected supply.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 3 | PWMA | TP3.P$1 (1), U1.D3 (*D3), U2.23 (PWMA) |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP4 · Host AIN1

AIN1 shares this row with ground and the S2 selected supply.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AIN1 | TP1.P$1 (1), U1.D4, U2.21 (AIN1) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP5 · Host AIN2

AIN2 shares this row with ground and the S2 selected supply.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AIN2 | TP2.P$1 (1), U1.D5 (*D5), U2.22 (AIN2) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP6.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP6.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP6 · Host PWMB

PWMB shares this row with ground and the S2 selected supply.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP7.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 3 | PWMB | TP6.P$1 (1), U1.D6 (*D6), U2.15 (PWMB) |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP7.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP7 · Host BIN1

BIN1 shares this row with ground and the S2 selected supply.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BIN1 | TP4.P$1 (1), U1.D7, U2.17 (BIN1) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP8.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP8.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP8 · Host BIN2

BIN2 shares this row with ground and the S2 selected supply.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BIN2 | TP5.P$1 (1), U1.D8, U2.16 (BIN2) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP9.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP9.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP9 · Host D9

D9 shares this row with ground and the S2 selected supply.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D9 | U1.D9 (*D9) |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 2 | PWR_RAIL | JP0.2, JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP10.2, JP11.2, JP12.2 and 2 more in the pin evidence |

## JP22 · I²C access

SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP20.2, U1.3.3V |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 4 | SCL_I2C_PORT | JP20.4, SJ4.2 |
| 3 | SDA_I2C_PORT | JP20.3, SJ3.2 |

## JP23 · Motor outputs

AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | AOUT1 | JP21.4, R1.2, R2.2, U2.1 (A01), U2.2 (A01) |
| 3 | AOUT2 | JP21.3, LED1.C, LED3.A, U2.5 (A02), U2.6 (A02) |
| 2 | BOUT1 | JP21.2, R3.2, R4.2, U2.11 (B01), U2.12 (B01) |
| 1 | BOUT2 | JP21.1, LED2.C, LED4.A, U2.7 (B02), U2.8 (B02) |

## JP20 · I²C access

SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP22.2, U1.3.3V |
| 1 | GND | C1.2, C2.2, C4.C (-), JP0.1, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1 and 24 more in the pin evidence |
| 4 | SCL_I2C_PORT | JP22.4, SJ4.2 |
| 3 | SDA_I2C_PORT | JP22.3, SJ3.2 |

## JP21 · Motor outputs

AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | AOUT1 | JP23.4, R1.2, R2.2, U2.1 (A01), U2.2 (A01) |
| 3 | AOUT2 | JP23.3, LED1.C, LED3.A, U2.5 (A02), U2.6 (A02) |
| 2 | BOUT1 | JP23.2, R3.2, R4.2, U2.11 (B01), U2.12 (B01) |
| 1 | BOUT2 | JP23.1, LED2.C, LED4.A, U2.7 (B02), U2.8 (B02) |
