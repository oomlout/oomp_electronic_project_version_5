# Red VThing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Power and I2C

FE310 IO0-2 and IO9-11, SCL/SDA shared with J4, EN, battery and USB supply. Position 9 can link to ground via NC/GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | EN | R4.2, U3.3 (EN) |
| 3 | IO0 | U6.25 (IO0) |
| 4 | IO1 | U6.26 (IO1) |
| 5 | IO2 | U6.27 (IO2) |
| 6 | IO9 | U6.33 (IO9) |
| 7 | IO10 | U6.34 (IO10) |
| 8 | IO11 | U6.35 (IO11) |
| 9 | N$4 | NC/GND0.2 |
| 2 | SCL | U6.37 (IO13), J4.4, R9.1 |
| 1 | SDA | U6.36 (IO12), J4.3, R10.1 |
| 12 | V_BATT | J3.2 (+), Q1.3 (D), U1.3 (VBAT) |
| 10 | V_USB | C5.1, C12.1, C15.+, D1.A, F1.2, FUSE0.2, Q1.1 (G), R11.2, R13.1, U1.4 (VIN) |

## J7 · UART and SPI

FE310 IO18-23, reset, RXI/TXO shared with U4, SPI clock/data, 3.3V and ground with one open pad.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C3.1, C16.1, R3.2, R6.2, R7.2, U3.5 (OUT), U6.11 (VDD_IO), U6.12 (OTP_AIVDD), U6.19 (AON_VDD_IO), U6.23 (AON_VDD), U6.32 (VDD_IO), U6.47 (VDD_IO) and 24 more in the pin evidence |
| 1 | GND | C1.2, C3.2, C4.2, C5.2, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 38 more in the pin evidence |
| 13 | GND | C1.2, C3.2, C4.2, C5.2, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 38 more in the pin evidence |
| 12 | IO18 | U6.40 (IO18) |
| 11 | IO19 | U6.41 (IO19) |
| 10 | IO20 | U6.42 (IO20) |
| 9 | IO21 | U6.43 (IO21) |
| 8 | IO22 | U6.44 (IO22) |
| 7 | IO23 | U6.45 (IO23) |
| 3 | RXI | U6.38 (IO16), U4.40 (PTB17) |
| 4 | SPI_MISO | U6.29 (IO4) |
| 5 | SPI_MOSI | U6.28 (IO3) |
| 6 | SPI_SCK | U6.31 (IO5), R1.1 |
| 2 | TXO | U6.39 (IO17), U4.39 (PTB16) |
| 14 | unconnected-(J7-Pad14) | — |
| 16 | !RESET | D4.2 (C), R6.1, S2.1, S2.2 (1), U6.24 (AON_ERST_N), U4.64 (PTD7) |
