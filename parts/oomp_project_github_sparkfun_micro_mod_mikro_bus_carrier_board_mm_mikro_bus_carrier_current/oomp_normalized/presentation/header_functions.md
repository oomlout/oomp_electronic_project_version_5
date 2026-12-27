# MM Mikro BUS Carrier · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Battery rail

V_BATT and ground reach the charger branch.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 27 more in the pin evidence |
| 1 | V_BATT | C3.1, D3.A, J3.2 (+), U1.3 (VBAT) |

## J6 · SPI and control

COPI, CIPO, SCK and CS share MIK_RST, MIK_INT and I2C_INT.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | J2.2, J5.2, J7.7 (+3.3V), J9.1 (VCC), J15.2 (3.3V), J15.74 (3.3V), JP4.2, MEAS0.2, MEAS0.4 (2) |
| 2 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 27 more in the pin evidence |
| 3 | I2C_!INT! | J15.16 (I2C_~{INT}) |
| 5 | MIK_INT | J7.15 (INT), J15.10 (D0) |
| 4 | MIK_RST | J7.2 (RST), J15.18 (D1/CAM_TRIG) |
| 6 | SPI_CIPO | J7.5 (CIPO), J15.61 (SPI_SDI) |
| 7 | SPI_COPI | J7.6 (COPI), J15.59 (SPI_SDO) |
| 8 | SPI_SCK | J7.4 (SCK), J15.57 (SPI_SCK) |
| 9 | SPI_!CS! | J7.3 (CS), J15.55 (SPI_~{CS}) |

## J7 · mikroBUS peripheral I/O

SCL, SDA, SPI, RX and TX accompany AN, PWM, interrupt, reset and power.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/mikrobus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | J2.2, J5.2, J6.1, J9.1 (VCC), J15.2 (3.3V), J15.74 (3.3V), JP4.2, MEAS0.2, MEAS0.4 (2) |
| 1 | AN | J15.34 (A0) |
| 8 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 26 more in the pin evidence |
| 9 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 26 more in the pin evidence |
| 15 | MIK_INT | J6.5, J15.10 (D0) |
| 2 | MIK_RST | J6.4, J15.18 (D1/CAM_TRIG) |
| 16 | PWM | J15.32 (PWM0) |
| 14 | RX | J15.19 (RX1) |
| 12 | SCL | J2.4, J5.4, J15.14 (I2C_SCL) |
| 11 | SDA | J2.3, J5.3, J15.12 (I2C_SDA) |
| 5 | SPI_CIPO | J6.6, J15.61 (SPI_SDI) |
| 6 | SPI_COPI | J6.7, J15.59 (SPI_SDO) |
| 4 | SPI_SCK | J6.8, J15.57 (SPI_SCK) |
| 3 | SPI_!CS! | J6.9, J15.55 (SPI_~{CS}) |
| 13 | TX | J15.17 (TX1) |
| 10 | VIN | BYP0.2, C1.1, C2.+, C13.1, D3.C, F2.2, J15.9 (USB_VIN), R5.2, U2.8 (IN) |

## J9 · SWD debug

SWDCK and SWDIO are paired with reset, 3.3 V and ground.

[Highlight B26](functional_blocks.html#B26) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | J2.2, J5.2, J6.1, J7.7 (+3.3V), J15.2 (3.3V), J15.74 (3.3V), JP4.2, MEAS0.2, MEAS0.4 (2) |
| 3 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 25 more in the pin evidence |
| 5 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 25 more in the pin evidence |
| 9 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 25 more in the pin evidence |
| 4 | SWDCK | J15.21 (SWDCK), SWDCK0.1 |
| 2 | SWDIO | J15.23 (SWDIO), SWDIO0.1 |
| 6 | unconnected-(J9-SWO-Pad6) | — |
| 10 | !RESET! | J15.6 (~{RESET}), S1.3 (2), S1.4 (2) |
