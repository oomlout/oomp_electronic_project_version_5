# Micro Mod Datalogging Carrier Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J14 · I2C and power

GND to U1. I2C_SCL to J3. I2C_SDA to J3. QWIIC_PWR to U1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 41 more in the pin evidence |
| 4 | I2C_SCL | J3.4, J6.14 (I2C_SCL), R4.1 |
| 3 | I2C_SDA | J3.3, J6.12 (I2C_SDA), R1.1 |
| 2 | QWIIC_PWR | C9.1, J3.2, JP1.2, U1.5 (OUT) |

## J13 · Reset

~{RESET} to J2.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !RESET! | J2.10 (~{RESET}), J6.6 (~{RESET}), S1.3 (2), S1.4 (2) |

## J9 · I2C interrupt

I2C_~{INT} to J6.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | I2C_!INT! | J6.16 (I2C_~{INT}) |

## J7 · Battery leads

GND to U1. V_BATT to U2.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 41 more in the pin evidence |
| 1 | V_BATT | C4.1, D3.A, J4.2 (+), U2.3 (VBAT) |

## J10 · Supply rails

3.3V_LP to U3. GND to U1.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V_LP | C8.1, C46.1, J5.4, J11.VCC, J12.1, R15.2, U3.5 (OUT) |
| 2 | 3.3V_LP | C8.1, C46.1, J5.4, J11.VCC, J12.1, R15.2, U3.5 (OUT) |
| 3 | 3.3V_LP | C8.1, C46.1, J5.4, J11.VCC, J12.1, R15.2, U3.5 (OUT) |
| 4 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 39 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 39 more in the pin evidence |
| 6 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 39 more in the pin evidence |

## J8 · Analog and I/O

A0 and A1 share this row with D0, D1 and PWM0 and PWM1.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | J6.34 (A0) |
| 2 | A1 | J6.38 (A1) |
| 5 | D0 | J6.10 (D0) |
| 6 | D1 | J6.18 (D1/CAM_TRIG) |
| 3 | PWM0 | J6.32 (PWM0) |
| 4 | PWM1 | J6.47 (PWM1) |

## J12 · External SPI

SPI_CIPO, SPI_COPI and SPI_SCK also reach J11. Use HEADER_CS and verify 3.3V_LP.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V_LP | C8.1, C46.1, J5.4, J10.1, J10.2, J10.3, J11.VCC, R15.2, U3.5 (OUT) |
| 6 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 41 more in the pin evidence |
| 5 | HEADER_!CS! | J6.40 (G0/BUS0) |
| 4 | SPI_CIPO | J6.61 (SPI_SDI), J11.DO/DAT0 (DAT0/SDO) |
| 3 | SPI_COPI | J6.59 (SPI_SDO), J11.DI/CMD (CMD/SDI) |
| 2 | SPI_SCK | J6.57 (SPI_SCK), J11.SCLK (CLK/SCK) |

## J5 · Low power UART

3.3V_LP to U3. GND to U1. RX1 to J6. TX1 to J6.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V_LP | C8.1, C46.1, J10.1, J10.2, J10.3, J11.VCC, J12.1, R15.2, U3.5 (OUT) |
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 41 more in the pin evidence |
| 2 | RX1 | J6.19 (RX1) |
| 3 | TX1 | J6.17 (TX1) |

## J2 · SWD debug

SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C6.1, C7.1, D4.2 (A1), J6.2 (3.3V), J6.74 (3.3V), MEAS0.2, MEAS0.4 (2), R13.2, R14.2, UNK3V3_LED0.2 |
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 39 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 39 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C13.2, C46.2 and 39 more in the pin evidence |
| 4 | SWDCK | J6.21 (SWDCK) |
| 2 | SWDIO | J6.23 (SWDIO) |
| 6 | unconnected-(J2-SWO-Pad6) | — |
| 10 | !RESET! | J6.6 (~{RESET}), J13.1, S1.3 (2), S1.4 (2) |
