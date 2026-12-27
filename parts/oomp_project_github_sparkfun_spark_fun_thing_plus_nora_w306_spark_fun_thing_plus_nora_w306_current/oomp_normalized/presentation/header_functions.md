# Spark Fun Thing Plus NORA W306 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · SWD debug

DNP probe row shares PA27/SWD_DATA and PB3/SWD_CLK with J1. Check reset and target reference.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C4.1, C10.1, I2C0.2, J1.27 (3.3V), J3.2, JP3.1, LED0.1, Q3.2 (S), Q4.2 (S), R19.1, R20.1 and 4 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C15.2, C19.2 and 57 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C15.2, C19.2 and 57 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C15.2, C19.2 and 57 more in the pin evidence |
| 2 | PA27/SWD_DATA | J1.13 (FREEBIE), U1.H2 (PA27/SWD_DATA/LP_UART_RTS/WLAN_ACT) |
| 4 | PB3/SWD_CLK/A0 | J1.24 (A0), U1.J2 (PB3/SWD_CLK/ADC) |
| 6 | unconnected-(J6-SWO-Pad6) | — |
| 10 | ~{RESET} | C11.1, J1.28 (~{RESET}), Q2.3 (C), S1.1, S1.2, U1.J3 (NRESET) |

## J1 · Thing Plus I/O

PA25 and PA26 reach J3. PB18 to PB21 share J4. PA7 and PA8 carry log serial. PA27 and PB3 parallel J6.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C1.1, C4.1, C10.1, I2C0.2, J3.2, J6.1 (VCC), JP3.1, LED0.1, Q3.2 (S), Q4.2 (S), R19.1, R20.1 and 4 more in the pin evidence |
| 11 | EN | R8.2, U3.3 (EN) |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C15.2, C19.2 and 59 more in the pin evidence |
| 22 | PA7/UART-LOG-TXD | Q2.6 (C), S2.1, S2.2, U1.A5 (PA7/UART_LOG_TXD/~{DWNLD}), U6.20 (RXD) |
| 23 | PA8/UART-LOG-RXD | U1.A6 (PA8/UART_LOG_RXD), U6.21 (TXD) |
| 4 | PA12 | JP1.1, U1.J9 (PA12/LP_UART_TXD/SPI1_PICO/I2S_MCLK) |
| 3 | PA13 | U1.J8 (PA13/LP_UART_RXD/SPI1_POCI/I2S_SD_TX1) |
| 6 | PA14 | U1.H9 (PA14/LP_UART_RTS/SPI1_CLK/I2S_SD_TX2) |
| 5 | PA15 | U1.H8 (PA15/LP_UART_CTS/SPI1_CS) |
| 2 | PA25/SCL | J3.4, R28.1, U1.C2 (PA25/LP_I2C_SCL/HSDM/LP_UART_RXD), U5.7 (SCL) |
| 1 | PA26/SDA | J3.3, R29.1, U1.C1 (PA26/LP_I2C_SDA/HSDP/LP_UART_TXD), U5.8 (SDA) |
| 13 | PA27/SWD_DATA | J6.2 (SWDIO), U1.H2 (PA27/SWD_DATA/LP_UART_RTS/WLAN_ACT) |
| 20 | PA28 | U1.B3 (PA28/BT_CK/RREF) |
| 21 | PA30 | S3.1, S3.2, U1.B1 (PA30/HS_PWM7) |
| 14 | PB1/LP_UART_TXD/A2 | U1.D8 (PB1/LP_UART_TXD/ADC) |
| 15 | PB2/LP_UART_RXD/A1 | U1.E8 (PB2/LP_UART_RXD/PCM_CLK/ADC) |
| 24 | PB3/SWD_CLK/A0 | J6.4 (SWDCLK), U1.J2 (PB3/SWD_CLK/ADC) |
| 17 | PB18/SPI0_PICO | J4.3 (CMD/SDI), U1.G9 (PB18/SPI0_PICO) |
| 16 | PB19/SPI0_POCI | J4.7 (DAT0/SDO), U1.G8 (PB19/SPI0_POCI/I2S_TX0) |
| 18 | PB20/SPI0_CLK | J4.5 (CLK/SCK), U1.F9 (PB20/SPI0_CLK/I2S_CLK) |
| 19 | PB21/SPI0_CS | J4.2 (DAT3/~{CS}), R16.2, U1.F8 (PB21/SPI0_CS/I2S_WS/QDEC_IDX) |
| 8 | PB22 | JP2.1, U1.E9 (PB22/I2S_SD_RX/QDEC_PHB) |
| 7 | PB23/SDPC | SDPC0.1, U1.C8 (PB23/I2S_MCLK/QDEC_PHA) |
| 12 | V_BATT | C6.1, C15.1, J2.2 (1), Q1.3 (D), U4.3 (VBAT), U5.2 (CELL), U5.3 (VDD) |
| 10 | V_USB | C19.1, D2.A, D6.5, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), R3.1, R5.2, R7.2, R10.1, R23.1, U4.4 (VIN) |
| 9 | WS2812-DO | D5.DO |
| 26 | unconnected-(J1-AREF/NC-Pad26) | — |
| 28 | ~{RESET} | C11.1, J6.10 (~{RESET}), Q2.3 (C), S1.1, S1.2, U1.J3 (NRESET) |
