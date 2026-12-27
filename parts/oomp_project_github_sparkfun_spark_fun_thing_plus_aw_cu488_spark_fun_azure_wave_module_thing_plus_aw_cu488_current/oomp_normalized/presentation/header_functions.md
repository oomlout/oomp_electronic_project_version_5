# Spark Fun Azure Wave Module Thing Plus AW CU488 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Log serial

PA7/UART-LOG-TXD and PA8/UART-LOG-RXD reach U1 with PA0, PA2 and PA4.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PA0 | U1.K8 (PA0) |
| 3 | PA2 | U1.K10 (PA2/MIC2_P) |
| 2 | PA4 | U1.K9 (PA4/MIC1_P) |
| 4 | PA7/UART-LOG-TXD | JP2.2, S2.1, S2.2, U1.K12 (PA7/UART-LOG-TXD/~{DWNLD}), U2.20 (RXD) |
| 5 | PA8/UART-LOG-RXD | U1.K13 (PA8/UART-LOG-RXD), U2.21 (TXD) |

## J7 · Port A

PA14, PA15, PA27 and PA28 reach U1 with ground.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, C7.2, C10.2, C19.2, D3.C, D4.C, D6.2, J1.25 (GND) and 113 more in the pin evidence |
| 2 | PA14 | U1.A12 (PA14) |
| 3 | PA15 | U1.B12 (PA15) |
| 4 | PA27 | U1.A9 (PA27/SWD_DATA) |
| 5 | PA28 | U1.A7 (PA28/RREF) |

## J1 · Thing Plus

PA16 to PA19 carry SPI, PA25 and PA26 share I²C with J3. LP_UART_RXD and LP_UART_TXD accompany A0 to A6 and GPIO.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C1.1, C2.1, C3.1, C4.1, C10.1, J3.2, LED0.1, R1.1, U1.F1 (VCC), U2.5 (VIO), U2.6 (VDD), U2.7 (VREGIN) and 1 more in the pin evidence |
| 28 | CHIP_EN | JP1.2, S1.1, S1.2, U1.K11 (CHIP_EN) |
| 11 | EN | R8.2, U3.3 (EN) |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C6.2, C7.2, C10.2, C19.2, D3.C, D4.C, D6.2, J2.1 (2) and 113 more in the pin evidence |
| 15 | LP_UART_RXD | U1.B13 (PA13/LP_UART_RXD) |
| 14 | LP_UART_TXD | U1.A13 (PA12/LP_UART_TXD) |
| 17 | PA16/PICO | U1.A11 (PA16/SPI0_PICO) |
| 16 | PA17/POCI | U1.B11 (PA17/SPI0_POCI) |
| 18 | PA18/SCK | U1.A10 (PA18/SPI0_CLK) |
| 4 | PA19/CS | U1.B10 (PA19/SPI0_CS) |
| 2 | PA25/SCL | J3.4, U1.A5 (PA25/HSDM/LP_I2C_SCL) |
| 1 | PA26/SDA | J3.3, U1.A6 (PA26/HSDP/LP_I2C_SDA) |
| 3 | PA30 | U1.A8 (PA30) |
| 20 | PB1/A4 | U1.A3 (PB1/ADC_4) |
| 19 | PB2/A5 | U1.A4 (PB2/ADC_5) |
| 5 | PB3/A6 | U1.B1 (PB3/SWD_CLK/ADC_6) |
| 24 | PB4/A0 | U1.B2 (PB4/SPI1_PICO/ADC_0) |
| 23 | PB5/A1 | U1.C1 (PB5/SPI1_POCI/ADC_1) |
| 22 | PB6/A2 | U1.C2 (PB6/SPI1_CLK/ADC_2) |
| 21 | PB7/A3 | U1.D1 (PB7/SPI1_CS/ADC_3) |
| 7 | PB22 | U1.K1 (PB22) |
| 6 | PB23 | U1.K2 (PB23) |
| 8 | PB26 | U1.K5 (PB26) |
| 9 | PB29 | R4.1, U1.K6 (PB29/AOUTP_R) |
| 13 | PB31 | U1.K7 (PB31/AOUTP_L) |
| 12 | V_BATT | C6.1, J2.2 (1), Q1.3 (D), U1.D2 (VBAT_MEAS), U4.3 (VBAT) |
| 10 | V_USB | C19.1, D2.A, D6.5, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), R3.1, R5.2, R7.2, R10.1, U4.4 (VIN) |
| 26 | unconnected-(J1-NC-Pad26) | — |
