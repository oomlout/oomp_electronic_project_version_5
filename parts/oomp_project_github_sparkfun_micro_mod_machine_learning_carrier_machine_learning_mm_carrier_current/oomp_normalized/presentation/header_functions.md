# Machine Learning MM Carrier · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J14 · I2C and power

3.3V to MEAS0. GND to U3. I2C_SCL to U4. I2C_SDA to U4.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C5.1, C22.1, C29.1, C30.1, C31.1, C46.1, D3.2 (A1), EN1.2, EN2.2, J2.1 (VCC) and 15 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 56 more in the pin evidence |
| 4 | I2C_SCL | J3.4, J4.14 (I2C_SCL), J7.4 (SCL), R4.1, U4.1 (SCL/SPC) |
| 3 | I2C_SDA | J3.3, J4.12 (I2C_SDA), J7.3 (SDA), R1.1, U4.4 (SDA/SDI/SDO) |

## J9 · Reset

~{RESET} to J2.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !RESET! | J2.10 (~{RESET}), J4.6 (~{RESET}), S1.3 (2), S1.4 (2) |

## J10 · Ground access

GND to U3.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 51 more in the pin evidence |
| 2 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 51 more in the pin evidence |
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 51 more in the pin evidence |
| 4 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 51 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 51 more in the pin evidence |
| 6 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 51 more in the pin evidence |

## J8 · Analog and I/O

A0, A1 and PWM0 join D0/HEADER_CS, D1/CAMERA_TRIG and PWM1/CAM_VDD.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | J4.34 (A0) |
| 2 | A1 | J4.38 (A1) |
| 5 | D0/HEADER_!CS! | J4.10 (D0), J5.4 |
| 6 | D1/CAMERA_TRIG | J4.18 (D1/CAM_TRIG), J7.18 (TRIG) |
| 3 | PWM0 | J4.32 (PWM0) |
| 4 | PWM1/CAM_VDD | J4.47 (PWM1), U3.3 (EN) |

## J5 · SPI expansion

SPI_CIPO, SPI_COPI and SPI_SCK also reach J11. HEADER_CS selects the external target.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D0/HEADER_!CS! | J4.10 (D0), J8.5 |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 56 more in the pin evidence |
| 3 | SPI_CIPO | J4.61 (SPI_SDI), J11.DO/DAT0 (DAT0/SDO) |
| 2 | SPI_COPI | J4.59 (SPI_SDO), J11.DI/CMD (CMD/SDI) |
| 1 | SPI_SCK | J4.57 (SPI_SCK), J11.SCLK (CLK/SCK) |

## J6 · Serial access

GND to U3. RX1 to J4. TX1 to J4.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 56 more in the pin evidence |
| 2 | RX1 | J4.19 (RX1) |
| 1 | TX1 | J4.17 (TX1) |

## J2 · SWD debug

SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C4.1, C5.1, C22.1, C29.1, C30.1, C31.1, C46.1, D3.2 (A1), EN1.2, EN2.2, J3.2 and 15 more in the pin evidence |
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 54 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 54 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C13.2, C22.2, C23.2, C29.2, C30.2, C31.2 and 54 more in the pin evidence |
| 4 | SWDCK | J4.21 (SWDCK) |
| 2 | SWDIO | J4.23 (SWDIO) |
| 6 | unconnected-(J2-SWO-Pad6) | — |
| 10 | !RESET! | J4.6 (~{RESET}), J9.1, S1.3 (2), S1.4 (2) |
