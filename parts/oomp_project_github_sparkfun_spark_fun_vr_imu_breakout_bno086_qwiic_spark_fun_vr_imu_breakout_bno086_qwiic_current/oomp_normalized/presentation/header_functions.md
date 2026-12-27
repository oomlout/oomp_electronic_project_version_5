# Spark Fun VR IMU Breakout BNO086 QWIIC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Shared I²C and UART pins

SCL/SCK/RX and SDA/MISO/TX expose alternate functions. SPI also needs MOSI and chip select on another row.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, C4.1, I2C0.2, J2.2, J3.2, J4.2, J6.2, LED0.1, PS0.1, PS1.1, R1.2, R3.2 and 5 more in the pin evidence |
| 1 | GND | ADR0.1, C1.2, C2.2, C3.2, C4.2, C5.2, J2.1, J3.1, J4.1, J6.1, R2.1, R7.1 and 4 more in the pin evidence |
| 4 | SCL/SCK/RX | J2.4, J3.4, J4.4, J6.3, R12.1, U2.19 (H_SCL/SCLK/RX) |
| 5 | SDA/MISO/TX | J2.3, J3.3, J4.3, J6.4, R13.1, U2.20 (H_SDA/MISO/TX) |
| 2 | unconnected-(J1-Pad2) | — |
| 6 | unconnected-(J1-Pad6) | — |

## J3 · Shared I²C and UART pins

SCL/SCK/RX and SDA/MISO/TX expose alternate functions. SPI also needs MOSI and chip select on another row.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, I2C0.2, J1.3, J2.2, J4.2, J6.2, LED0.1, PS0.1, PS1.1, R1.2, R3.2 and 5 more in the pin evidence |
| 1 | GND | ADR0.1, C1.2, C2.2, C3.2, C4.2, C5.2, J1.1, J2.1, J4.1, J6.1, R2.1, R7.1 and 4 more in the pin evidence |
| 4 | SCL/SCK/RX | J1.4, J2.4, J4.4, J6.3, R12.1, U2.19 (H_SCL/SCLK/RX) |
| 3 | SDA/MISO/TX | J1.5, J2.3, J4.3, J6.4, R13.1, U2.20 (H_SDA/MISO/TX) |

## J6 · I²C access + SPI access + UART serial

Exposes 3.3V, ADDR/MOSI, GND, PS0/WAKE, SCL/SCK/RX, SDA/MISO/TX, ~{CS} and more · connects to U2 BNO086 / J1 CONN_06NO_SILK_FEMALE_PTH

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, I2C0.2, J1.3, J2.2, J3.2, J4.2, LED0.1, PS0.1, PS1.1, R1.2, R3.2 and 5 more in the pin evidence |
| 5 | ADDR/MOSI | ADR0.2, R3.1, U2.17 (H_SA0/MOSI) |
| 1 | GND | ADR0.1, C1.2, C2.2, C3.2, C4.2, C5.2, J1.1, J2.1, J3.1, J4.1, R2.1, R7.1 and 4 more in the pin evidence |
| 7 | PS0/WAKE | J8.2, PS0.2, R7.2, U2.6 (PS0/WAKE) |
| 3 | SCL/SCK/RX | J1.4, J2.4, J3.4, J4.4, R12.1, U2.19 (H_SCL/SCLK/RX) |
| 4 | SDA/MISO/TX | J1.5, J2.3, J3.3, J4.3, R13.1, U2.20 (H_SDA/MISO/TX) |
| 6 | ~{CS} | U2.18 (~{H_CS}) |
| 8 | ~{RST} | J7.1, R1.1, U2.11 (~{RST}) |

## J5 · Boot mode contact

The BOOT pin provides access to the IMU boot control.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{BOOT} | R6.1, U2.4 (~{BOOT}) |

## J7 · Control and status

Use the control or status pins · Exposes ~{INT}, ~{RST} · connects to U2 BNO086 / J6 SPI

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ~{INT} | U2.14 (~{H_INT}) |
| 1 | ~{RST} | J6.8, R1.1, U2.11 (~{RST}) |

## J8 · Control and status

Use the control or status pins · Exposes PS0/WAKE, PS1 · connects to U2 BNO086 / J6 SPI

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | PS0/WAKE | J6.7, PS0.2, R7.2, U2.6 (PS0/WAKE) |
| 1 | PS1 | PS1.2, R8.2, U2.5 (PS1) |
