# Red Five · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP13 · GPIO and I2C

IO9-11 and SCL/SDA connect to U4. Pin 1 and the extra isolated PCB lands have no assigned signal.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | IO9 | U4.33 (IO9) |
| 3 | IO10 | U4.34 (IO10) |
| 4 | IO11 | U4.35 (IO11) |
| 6 | SCL | U4.37 (IO13), J4.4, JP2.1A (1), JP2.1B (1), R9.1 |
| 5 | SDA | U4.36 (IO12), J4.3, JP2.2A (2), JP2.2B (2), R10.1 |
| 1 | unconnected-(JP13-Pad1) | — |

## JP2 · SPI and I2C

Paired lands for FE310 IO0-2, SCL/SDA, SPI clock and data and ground. Both position 3 lands are unassigned.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4A | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 57 more in the pin evidence |
| 4B | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 57 more in the pin evidence |
| 10A | IO0 | U4.25 (IO0) |
| 10B | IO0 | U4.25 (IO0) |
| 9A | IO1 | U4.26 (IO1) |
| 9B | IO1 | U4.26 (IO1) |
| 8A | IO2 | U4.27 (IO2) |
| 8B | IO2 | U4.27 (IO2) |
| 3A | — | — |
| 3B | — | — |
| 1A | SCL | U4.37 (IO13), J4.4, JP13.6, R9.1 |
| 1B | SCL | U4.37 (IO13), J4.4, JP13.6, R9.1 |
| 2A | SDA | U4.36 (IO12), J4.3, JP13.5, R10.1 |
| 2B | SDA | U4.36 (IO12), J4.3, JP13.5, R10.1 |
| 6A | SPI_MISO | U4.29 (IO4) |
| 6B | SPI_MISO | U4.29 (IO4) |
| 7A | SPI_MOSI | U4.28 (IO3) |
| 7B | SPI_MOSI | U4.28 (IO3) |
| 5A | SPI_SCK | U4.31 (IO5), R1.1 |
| 5B | SPI_SCK | U4.31 (IO5), R1.1 |

## JP10 · Power and wake

Paired VIN, 3.3V, 5V, reset, wake and return contacts reach supply stages and FE310.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C16.1, R3.2, R6.2, R7.2, U3.5 (OUT), U4.11 (VDD_IO), U4.12 (OTP_AIVDD), U4.19 (AON_VDD_IO), U4.23 (AON_VDD), U4.32 (VDD_IO), U4.47 (VDD_IO), Y1.4 (VCC) and 34 more in the pin evidence |
| 5@2 | 3.3V | C16.1, R3.2, R6.2, R7.2, U3.5 (OUT), U4.11 (VDD_IO), U4.12 (OTP_AIVDD), U4.19 (AON_VDD_IO), U4.23 (AON_VDD), U4.32 (VDD_IO), U4.47 (VDD_IO), Y1.4 (VCC) and 34 more in the pin evidence |
| 7 | 3.3V | C16.1, R3.2, R6.2, R7.2, U3.5 (OUT), U4.11 (VDD_IO), U4.12 (OTP_AIVDD), U4.19 (AON_VDD_IO), U4.23 (AON_VDD), U4.32 (VDD_IO), U4.47 (VDD_IO), Y1.4 (VCC) and 34 more in the pin evidence |
| 7@2 | 3.3V | C16.1, R3.2, R6.2, R7.2, U3.5 (OUT), U4.11 (VDD_IO), U4.12 (OTP_AIVDD), U4.19 (AON_VDD_IO), U4.23 (AON_VDD), U4.32 (VDD_IO), U4.47 (VDD_IO), Y1.4 (VCC) and 34 more in the pin evidence |
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), Q1.2 (S), R2.2, R4.2, R15.2, U2.1 (IN), U3.1 (IN), U3.3 (EN), TP8.P$1 (1) |
| 4@2 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), Q1.2 (S), R2.2, R4.2, R15.2, U2.1 (IN), U3.1 (IN), U3.3 (EN), TP8.P$1 (1) |
| 2 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 55 more in the pin evidence |
| 2@2 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 55 more in the pin evidence |
| 3 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 55 more in the pin evidence |
| 3@2 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 55 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN) |
| 1@2 | VIN | C5.+, D1.C, IC3.3 (IN) |
| 6 | !RESET | D4.2 (C), R6.1, S2.A2 (1), U4.24 (AON_ERST_N), J5.10 (~{RESET}), U6.64 (PTD7) |
| 6@2 | !RESET | D4.2 (C), R6.1, S2.A2 (1), U4.24 (AON_ERST_N), J5.10 (~{RESET}), U6.64 (PTD7) |
| 8 | !WAKE | D2.2 (C), R7.1, S1.A2 (1), U4.18 (AON_DWAKEUP_N) |
| 8@2 | !WAKE | D2.2 (C), R7.1, S1.A2 (1), U4.18 (AON_DWAKEUP_N) |

## J5 · FE310 JTAG

TCK, TDI, TDO, TMS and reset reach the FE310 and U6 with 3.3V and ground. One unused contact.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C16.1, R3.2, R6.2, R7.2, U3.5 (OUT), U4.11 (VDD_IO), U4.12 (OTP_AIVDD), U4.19 (AON_VDD_IO), U4.23 (AON_VDD), U4.32 (VDD_IO), U4.47 (VDD_IO), Y1.4 (VCC) and 37 more in the pin evidence |
| 3 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 56 more in the pin evidence |
| 5 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 56 more in the pin evidence |
| 9 | GND | C1.2, C3.-, C4.2, C5.-, C9.2, C10.2, C12.2, C15.-, C16.2, C23.2, C24.2, D2.1 (A) and 56 more in the pin evidence |
| 4 | TCK | U4.13 (JTAG_TCK), U6.62 (PTD5) |
| 8 | TDI | U4.16 (JTAG_TDI), U6.59 (PTD2/LLWU_P13) |
| 6 | TDO | U4.14 (JTAG_TDO), U6.2 (PTE1/LLWU_P0) |
| 2 | TMS | U4.15 (JTAG_TMS), U6.63 (PTD6/LLWU_P15) |
| 7 | unconnected-(J5-KEY-Pad7) | — |
| 10 | !RESET | D4.2 (C), R6.1, S2.A2 (1), U4.24 (AON_ERST_N), JP10.6, JP10.6@2 (6), U6.64 (PTD7) |

## JP11 · GPIO and serial

Paired contacts expose FE310 IO18-23 and RXI/TXO shared with U6.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | IO18 | U4.40 (IO18) |
| 3@2 | IO18 | U4.40 (IO18) |
| 4 | IO19 | U4.41 (IO19) |
| 4@2 | IO19 | U4.41 (IO19) |
| 5 | IO20 | U4.42 (IO20) |
| 5@2 | IO20 | U4.42 (IO20) |
| 6 | IO21 | U4.43 (IO21) |
| 6@2 | IO21 | U4.43 (IO21) |
| 7 | IO22 | U4.44 (IO22) |
| 7@2 | IO22 | U4.44 (IO22) |
| 8 | IO23 | U4.45 (IO23) |
| 8@2 | IO23 | U4.45 (IO23) |
| 1 | RXI | U4.38 (IO16), LED3.C, U6.40 (PTB17) |
| 1@2 | RXI | U4.38 (IO16), LED3.C, U6.40 (PTB17) |
| 2 | TXO | U4.39 (IO17), D5.C, U6.39 (PTB16) |
| 2@2 | TXO | U4.39 (IO17), D5.C, U6.39 (PTB16) |
