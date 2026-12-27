# sparkfun 9dof razor imu · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · VIN input

VIN to U1.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | C1.1, C3.1, D1.C, D2.A, F1.2, S1.1 (O), U1.1 (IN), U2.4 (VIN) |

## J6 · Battery leads

GND to U1. V_BATT to U2.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 22 more in the pin evidence |
| 2 | V_BATT | C4.1, D1.A, J1.2 (1), U2.3 (VBAT) |

## J4 · Analog and I/O

A0 through A4 and D8/D9 reach U4.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U4.3 (PA02(AIN0/DAC)) |
| 2 | A1 | U4.7 (PB08(AIN2/SER4:0/TC4:0)) |
| 3 | A2 | U4.8 (PB09(AIN3/SER4:1/TC4:1)) |
| 4 | A3 | U4.9 (PA04(AIN4/REFB/SER0:0/TC0:0)) |
| 5 | A4 | U4.10 (PA05(AIN5/SER0:1/TC0:1)) |
| 6 | D8 | U4.11 (PA06(AIN6/SER0:2/TC1:0)) |
| 7 | D9 | U4.12 (PA07(AIN7/SER0:3/TC1:1)) |

## J5 · Digital serial

D0/RXI and D1/TXO reach U4. D10 to D13 are not the SD_SCK and SD data nets.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C2.1, C5.1, C7.1, C8.1, C11.1, J3.VCC, J7.2, JP3.1 (VCC), R1.2, R2.2, R3.2, R6.2 and 11 more in the pin evidence |
| 6 | D0/RXI | U4.16 (PA11(AIN19/SER0:3+)) |
| 5 | D1/TXO | U4.15 (PA10(AIN18/SER0:2+)) |
| 4 | D10 | U4.27 (PA18(SER1:2+)) |
| 3 | D11 | U4.25 (PA16(I2C/SER1:0+)) |
| 2 | D12 | U4.28 (PA19(SER1:3+)) |
| 1 | D13 | R9.2, U4.26 (PA17(I2C/SER1:1+)) |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 22 more in the pin evidence |

## J7 · I2C and power

3.3V to U1. GND to U1. SCL to U3. SDA to U3.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C5.1, C7.1, C8.1, C11.1, J3.VCC, J5.7, JP3.1 (VCC), R1.2, R2.2, R3.2, R6.2 and 11 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 22 more in the pin evidence |
| 4 | SCL | R2.1, U3.23 (SCL/SCLK), U4.32 (PA23(I2C/SER3:0+)) |
| 3 | SDA | R1.1, U3.24 (SDA/SDI), U4.31 (PA22(I2C/SER3:0+)) |

## JP3 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C5.1, C7.1, C8.1, C11.1, J3.VCC, J5.7, J7.2, R1.2, R2.2, R3.2, R6.2 and 11 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 21 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 21 more in the pin evidence |
| 4 | SWCLK | TP1.P$1 (1), U4.45 (PA30(SWCLK/SER1:2+)) |
| 2 | SWDIO | TP2.P$1 (1), U4.46 (PA31(SWDIO/SER1:3+)) |
| 9 | unconnected-(JP3-GNDDTCT-Pad9) | — |
| 7 | unconnected-(JP3-KEY-Pad7) | — |
| 8 | unconnected-(JP3-NC/TDI-Pad8) | — |
| 6 | unconnected-(JP3-SWO/TDO-Pad6) | — |
| 10 | ~{RESET} | R8.1, U4.40 (~{RESET}) |
