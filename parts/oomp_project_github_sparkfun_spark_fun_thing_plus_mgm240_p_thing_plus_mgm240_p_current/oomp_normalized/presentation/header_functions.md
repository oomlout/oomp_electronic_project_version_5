# Thing Plus MGM240 P · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Debug and trace

PA01 to PA03 carry SWCLK, SWDIO and SWO. PA05 and PA06 are serial. PC04 and PC05 carry PTI data and frame.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C14.1, C18.1, C19.1, C20.1, C21.1, FB1.2, I2C0.2 and 24 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 10 | PTI_DATA/PC04 | J1.8 (GPIO1), U1.27 (PC04), U3.N1 (USART4_RX/PB8) |
| 9 | PTI_FRAME/PC05 | J1.9 (GPIO0), U1.28 (PC05), U3.N2 (PC5/USART4_CS) |
| 4 | RX/PA06 | R20.2, R21.2, U1.13 (PA06) |
| 8 | SWCLK/PA01 | U1.8 (TCK/SWCLK/PA01), U3.C1 (PA1) |
| 7 | SWDIO/PA02 | U1.9 (TMS/SWDIO/PA02), U3.C2 (PA0), U3.D3 (PB15) |
| 6 | SWO/PA03 | U1.10 (TDO/SWO/PA03), U3.E3 (PA4/UART0_RX) |
| 5 | TX/PA05 | J1.14 (TX), U1.12 (PA05), U3.K1 (PC0), U3.L2 (PC3/USART2_RX) |
| 3 | ~{RESET} | JP1.2, S1.3 (2), S1.4 (2), U1.31 (~{RESET}), U3.D1 (PA3) |

## J1 · Thing Plus I/O

PB03 and PB04 reach J3. PC02, PC03 and PC06 reach J5. Check RX routing and JP1 reset selection.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C14.1, C18.1, C19.1, C20.1, C21.1, FB1.2, I2C0.2 and 24 more in the pin evidence |
| 24 | A0 | D3_ISO0.2, JP1.1 |
| 11 | EN | R2.2, U2.3 (EN) |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 68 more in the pin evidence |
| 15 | Net-(J1-RX) | R21.1 |
| 28 | Net-(J1-~{RESET}) | JP1.3 |
| 6 | PA00 | U1.7 (PA00) |
| 7 | PA04 | U1.11 (TDI/PA04) |
| 5 | PB00 | U1.6 (VDAC0_CH0/PB00) |
| 4 | PB01 | U1.5 (VDAC0_CH1/PB01) |
| 3 | PB02 | U1.4 (VDAC1_CH0/PB02) |
| 20 | PC00 | U1.22 (PC00) |
| 19 | PC01 | U1.24 (PC01) |
| 13 | PC07 | U1.30 (PC07) |
| 21 | PD00 | U1.21 (PD00) |
| 22 | PD01 | U1.20 (PD01) |
| 23 | PD02 | U1.19 (PD02) |
| 17 | PICO/PC03 | J5.3 (CMD/SDI), U1.26 (PC03) |
| 16 | POCI/PC06 | J5.7 (DAT0/SDO), U1.29 (PC06) |
| 8 | PTI_DATA/PC04 | J7.10, U1.27 (PC04), U3.N1 (USART4_RX/PB8) |
| 9 | PTI_FRAME/PC05 | J7.9, U1.28 (PC05), U3.N2 (PC5/USART4_CS) |
| 18 | SCK/PC02 | J5.5 (CLK/SCK), U1.25 (PC02) |
| 2 | SCL/PB03 | J3.4, R7.1, U1.3 (VDAC1_CH1/PB03), U5.7 (SCL) |
| 1 | SDA/PB04 | J3.3, R8.1, U1.2 (PB04), U5.8 (SDA) |
| 14 | TX/PA05 | J7.5, U1.12 (PA05), U3.K1 (PC0), U3.L2 (PC3/USART2_RX) |
| 12 | V_BATT | C16.1, C17.1, J4.2 (+), Q1.3 (D), U4.3 (VBAT), U5.2 (CELL), U5.3 (VDD) |
| 10 | V_USB | C11.1, C15.1, D1.A, D3.5, J2.VBUS1 (VBUS), J2.VBUS2 (VBUS), LP0.2, Q1.1 (G), R3.2, R4.2, U3.A11 (VREGI), U3.B12 (VBUS) and 1 more in the pin evidence |
| 26 | unconnected-(J1-AREF/NC-Pad26) | — |
