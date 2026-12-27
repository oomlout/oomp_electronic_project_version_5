# DA16200 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Debug contacts

TCLK and TMS are named. TDI, TDO and reset positions land on GPIOC8, GPIOC7 and GPIOC6. Check their functions.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C9.1, CH_PWR0.2, DA_MEAS0.2, I2C_PU0.2, J2.27 (3V3), J3.2, LED0.2, R13.2, R20.2, S1.1 (O), U7.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C7.2, C8.2, C9.2, C10.2, D5.2, J2.25 (GND), J3.1, J4.1 (-), J5.GND and 19 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C7.2, C8.2, C9.2, C10.2, D5.2, J2.25 (GND), J3.1, J4.1 (-), J5.GND and 19 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C7.2, C8.2, C9.2, C10.2, D5.2, J2.25 (GND), J3.1, J4.1 (-), J5.GND and 19 more in the pin evidence |
| 10 | GPIOC6 | J2.9 (GPIO0), U1.11 (GPIOC6) |
| 6 | GPIOC7 | GPIOC7.1, U1.10 (GPIOC7) |
| 8 | GPIOC8 | U1.9 (GPIOC8) |
| 4 | TCLK | U1.8 (JTAG_TCLK) |
| 2 | TMS | TMS0.1, U1.7 (JTAG_TMS) |
| 7 | unconnected-(J7-KEY-Pad7) | — |

## J2 · Thing Plus

I²C, U1RXI and U1TXO, A_CH2 and A_CH3 and SPI PICO, POCI and CSB. Check RESET/SPI_CLK. A0 to A3 are open.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C1.1, C9.1, CH_PWR0.2, DA_MEAS0.2, I2C_PU0.2, J3.2, J7.1 (VCC), LED0.2, R13.2, R20.2, S1.1 (O), U7.5 (OUT) |
| 19 | A_CH2 | U1.31 (GPIOA2) |
| 20 | A_CH3 | U1.30 (GPIOA3) |
| 11 | EN | R16.1, U7.3 (EN) |
| 25 | GND | C1.2, C2.2, C3.2, C7.2, C8.2, C9.2, C10.2, D5.2, J3.1, J4.1 (-), J5.GND, J5.GND2 (GND) and 21 more in the pin evidence |
| 4 | GPIOA10 | U1.23 (GPIOA10) |
| 9 | GPIOC6 | J7.10 (~{RESET}), U1.11 (GPIOC6) |
| 8 | HDR_RTC_WAKE2 | R7.2, U1.14 (RTC_WAKE_UP2) |
| 2 | I2C_SCL | J3.4, R10.1, U1.32 (GPIOA1) |
| 1 | I2C_SDA | J3.3, R17.1, U1.33 (GPIOA0) |
| 6 | RTC_PWR_KEY | S1.2 (P), U1.3 (RTC_PWR_KEY) |
| 7 | RTC_WAKE1 | R5.2, U1.4 (RTC_WAKE_UP) |
| 3 | SPI_CSB | R20.1, U1.27 (GPIOA6) |
| 17 | SPI_PICO | U1.25 (GPIOA8) |
| 16 | SPI_POCI | U1.24 (GPIOA9) |
| 5 | STAT_LED | D4.A, U1.22 (GPIOA11) |
| 15 | U1RXI | U1.28 (GPIOA5) |
| 14 | U1TXO | U1.29 (GPIOA4) |
| 12 | V_BATT | C10.1, J4.2 (+), Q1.3 (D), U3.3 (VBAT) |
| 10 | V_USB | C7.1, CHG_LED0.2, D2.A, D5.5, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), R15.2, R18.1, U3.4 (VIN) |
| 24 | unconnected-(J2-A0-Pad24) | — |
| 23 | unconnected-(J2-A1-Pad23) | — |
| 22 | unconnected-(J2-A2-Pad22) | — |
| 21 | unconnected-(J2-A3-Pad21) | — |
| 13 | unconnected-(J2-FREE-Pad13) | — |
| 26 | unconnected-(J2-NC-Pad26) | — |
| 28 | ~{RESET} | R13.1, RST0.1, S2.3 (2) |
| 18 | ~{RESET}/SPI_CLK | RST0.2, U1.26 (GPIOA7) |
