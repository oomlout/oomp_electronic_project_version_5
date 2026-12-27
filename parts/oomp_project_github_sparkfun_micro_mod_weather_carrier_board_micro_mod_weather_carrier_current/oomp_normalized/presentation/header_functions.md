# Micro Mod Weather Carrier · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J14 · I2C and power

3.3V to MEAS0. GND to U1. I2C_SCL to U1. I2C_SDA to U1.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C5.1, C6.1, C46.1, D3.C, D5.C, D7.A, D9.C, J2.1 (VCC), J3.2, J11.VCC and 18 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 58 more in the pin evidence |
| 4 | I2C_SCL | J3.4, J15.14 (I2C_SCL), R4.1, U1.4 (SCK/SCL), U2.3 (SCL) |
| 3 | I2C_SDA | J3.3, J15.12 (I2C_SDA), R1.1, U1.3 (SDI/SDA), U2.2 (SDA) |

## J8 · Ground access

GND to U1.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 57 more in the pin evidence |
| 2 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 57 more in the pin evidence |

## J9 · PWM outputs

PWM0 to J15. PWM1 to J15.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | PWM0 | J15.32 (PWM0) |
| 1 | PWM1 | J15.47 (PWM1) |

## J12 · Serial access

GND to U1. RX2 to J15. TX2 to J15.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 58 more in the pin evidence |
| 2 | RX2 | J15.20 (RX2) |
| 1 | TX2 | J15.22 (TX2) |

## J6 · Serial access

GND to U1. RX1 to J15. TX1 to J15.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 58 more in the pin evidence |
| 2 | RX1 | J15.19 (RX1) |
| 1 | TX1 | J15.17 (TX1) |

## J5 · SPI expansion

SPI_CIPO, SPI_COPI and SPI_SCK also reach J11. HEADER_CS selects the external target.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 58 more in the pin evidence |
| 4 | HEADER_!CS! | J15.44 (G2/BUS2) |
| 3 | SPI_CIPO | J11.DO/DAT0 (DAT0/SDO), J15.61 (SPI_SDI), U3.12 (MISO) |
| 2 | SPI_COPI | J11.DI/CMD (CMD/SDI), J15.59 (SPI_SDO), U3.13 (MOSI/I2CD) |
| 1 | SPI_SCK | J11.SCLK (CLK/SCK), J15.57 (SPI_SCK), U3.11 (SCL/I2CL) |

## J2 · SWD debug

SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C4.1, C5.1, C6.1, C46.1, D3.C, D5.C, D7.A, D9.C, J3.2, J11.VCC, J14.2 and 18 more in the pin evidence |
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 56 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 56 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2 and 56 more in the pin evidence |
| 4 | SWDCK | J15.21 (SWDCK) |
| 2 | SWDIO | J15.23 (SWDIO), TP1.P$1 (1) |
| 6 | unconnected-(J2-SWO-Pad6) | — |
| 10 | !RESET! | J15.6 (~{RESET}), S1.3 (2), S1.4 (2) |
