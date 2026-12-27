# Red Board Turbo · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP7 · Arduino shield

D0/RXI, D1/TXO, D2 to D13, SPI clock and data, SCL and SDA, A0 to A5, reset, VIN and VUSB.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | C5.1, C8.1, C11.1, C12.1, C13.1, C14.1, D7.1 (VDD), J2.2, JP6.1 (VCC), L1.1, R7.2, R8.2 and 10 more in the pin evidence |
| IOREF | 3.3V | C5.1, C8.1, C11.1, C12.1, C13.1, C14.1, D7.1 (VDD), J2.2, JP6.1 (VCC), L1.1, R7.2, R8.2 and 10 more in the pin evidence |
| VCC | 3.3V | C5.1, C8.1, C11.1, C12.1, C13.1, C14.1, D7.1 (VDD), J2.2, JP6.1 (VCC), L1.1, R7.2, R8.2 and 10 more in the pin evidence |
| A0 | A0 | U4.3 (PA02(AIN0/DAC)) |
| A1 | A1 | U4.7 (PB08(AIN2/SER4:0/TC4:0)) |
| A2 | A2 | U4.8 (PB09(AIN3/SER4:1/TC4:1)) |
| A3 | A3 | U4.9 (PA04(AIN4/REFB/SER0:0/TC0:0)) |
| A4 | A4 | U4.10 (PA05(AIN5/SER0:1/TC0:1)) |
| A5 | A5 | U4.47 (PB02(AIN10/SER5:0)) |
| AREF | AREF | U4.4 (PA03(AIN1/REFA)) |
| D0 | D0/RXI | U4.16 (PA11(AIN19/SER0:3+)) |
| D1 | D1/TXO | U4.15 (PA10(AIN18/SER0:2+)) |
| D2 | D2 | U4.23 (PA14(XIN/SER2:2+)) |
| D3 | D3 | U4.14 (PA09(I2C/AIN17/SER0:1+)) |
| D4 | D4 | U4.13 (PA08(I2C/AIN16/SER0:0+)) |
| D5 | D5 | U4.24 (PA15(XOUT/SER2:3+)) |
| D6 | D6 | U4.29 (PA20(SER5:2+)) |
| D7 | D7 | U4.30 (PA21(SER5:3+)) |
| D8 | D8 | U4.11 (PA06(AIN6/SER0:2/TC1:0)) |
| D9 | D9 | U4.12 (PA07(AIN7/SER0:3/TC1:1)) |
| D10 | D10 | U4.27 (PA18(SER1:2+)) |
| D11 | D11 | U4.25 (PA16(I2C/SER1:0+)) |
| D12 | D12 | U4.28 (PA19(SER1:3+)) |
| D13 | D13 | Q2.1 (G), R12.2, U4.26 (PA17(I2C/SER1:1+)) |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.2, C11.2, C12.2 and 35 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.2, C11.2, C12.2 and 35 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.2, C11.2, C12.2 and 35 more in the pin evidence |
| GND@4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.2, C11.2, C12.2 and 35 more in the pin evidence |
| SCL | SCL | J2.4, U4.32 (PA23(I2C/SER3:0+)) |
| SDA | SDA | J2.3, U4.31 (PA22(I2C/SER3:0+)) |
| MISO | SPI_MISO | U4.21 (PA12(I2C/SER2:0+)) |
| MOSI | SPI_MOSI | U4.19 (PB10(SER4:2+)) |
| SCK | SPI_SCK | U4.20 (PB11(SER4:3+)) |
| VIN | VIN | C3.1, C4.1, D1.C, D2.A, JP3.PWR, Q1.2 (S), R4.2, R5.2, U1.4 (VIN), U2.5 (VCC), U3.1 (IN), U3.3 (EN) |
| 5V | VUSB | C1.1, F1.2, Q1.3 (D) |
| RESET@1 | ~{RESET} | JP6.10 (NRESET), R11.1, S1.1, S1.2 (1), U4.40 (~{RESET}) |
| RESET@2 | ~{RESET} | JP6.10 (NRESET), R11.1, S1.1, S1.2 (1), U4.40 (~{RESET}) |

## JP6 · SWD programming

LED/SWCLK and RX_LED/SWDIO reach U4 with reset, 3.3V and ground.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C8.1, C11.1, C12.1, C13.1, C14.1, D7.1 (VDD), J2.2, JP7.3.3V, JP7.IOREF, JP7.VCC, L1.1 and 12 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.2, C11.2, C12.2 and 37 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.2, C11.2, C12.2 and 37 more in the pin evidence |
| 4 | LED/SWCLK | D7.4 (DI), U4.45 (PA30(SWCLK/SER1:2+)) |
| 2 | RX_LED/SWDIO | D6.C, TP1.P$1 (1), U4.46 (PA31(SWDIO/SER1:3+)) |
| 9 | unconnected-(JP6-GNDDTCT-Pad9) | — |
| 7 | unconnected-(JP6-KEY-Pad7) | — |
| 8 | unconnected-(JP6-NC/TDI-Pad8) | — |
| 6 | unconnected-(JP6-SWO/TDO-Pad6) | — |
| 10 | ~{RESET} | JP7.RESET@1 (~{RESET}), JP7.RESET@2 (~{RESET}), R11.1, S1.1, S1.2 (1), U4.40 (~{RESET}) |
