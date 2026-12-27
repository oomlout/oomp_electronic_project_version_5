# Pi Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. SPI2, UART1, GPIO and I2C1 translate to JP1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C1.1, C5.1, C7.1, R4.2, R5.2, U1.1 (VREF1), U6.5 (VCCA), U6.6 (OE), U7.5 (VCCA), U7.6 (OE), U2.12 (1.8V) |
| 10 | 3.3V | U2.10 (3.3V), U2.8 (3.3V) |
| 8 | 3.3V | U2.10 (3.3V), U2.8 (3.3V) |
| 14 | DCIN | Q1.2 (S), U2.14 (DCIN) |
| 19 | FAULT | U2.19 (FAULT) |
| 69 | FW_RCVR | U2.69 (FW_RCVR) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 26 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 26 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 26 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 26 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 26 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 26 more in the pin evidence |
| 35 | GP12_PWM0 | U6.2 (A2), U2.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | U6.3 (A3), U2.33 (GP13_PWM1) |
| 48 | GP14 | U6.1 (A1), U2.48 (GP14) |
| 42 | GP15 | U2.42 (GP15) |
| 41 | GP19_I2C_1_SCL | R4.1, U1.2 (SCL1), U2.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | R5.1, U1.3 (SDA1), U2.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | U2.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | U2.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | U2.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | U2.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | U2.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | U2.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | U6.4 (A4), U2.24 (GP44) |
| 26 | GP45 | U6.7 (A5), U2.26 (GP45) |
| 28 | GP46 | U6.8 (A6), U2.28 (GP46) |
| 30 | GP47 | U6.9 (A7), U2.30 (GP47) |
| 32 | GP48 | U6.10 (A8), U2.32 (GP48) |
| 34 | GP49 | U2.34 (GP49) |
| 60 | GP77_SD_0_CD# | U2.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | U2.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | U2.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | U2.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | U2.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | U2.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | U2.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | U2.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | U7.3 (A3), U2.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | U7.8 (A6), U2.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | U7.9 (A7), U2.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | U7.4 (A4), U2.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | U7.7 (A5), U2.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | U2.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | U2.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | U7.2 (A2), U2.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | U7.1 (A1), U2.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | U2.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | U2.27 (GP135_UART_2_TX) |
| 25 | GP165 | U2.25 (GP165) |
| 37 | GP182_PWM2 | U2.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | U2.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | U2.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | U2.67 (OSC_CLK_OUT_0) |
| 21 | PSW | U2.21 (PSW) |
| 17 | PWRBTN# | R10.1, U2.17 (PWRBTN#) |
| 31 | RCVR_MODE | U2.31 (RCVR_MODE) |
| 36 | RESET_OUT# | U2.36 (RESET_OUT#) |
| 18 | USB_DN | U2.18 (USB_DN) |
| 16 | USB_DP | U2.16 (USB_DP) |
| 3 | USB_ID | U2.3 (USB_ID) |
| 20 | USB_VBUS | U2.20 (USB_VBUS) |
| 2 | VSYS | C8.1, C9.1, D1.A, D3.A, L1.P$2 (2), Q1.3 (D), R7.2, R9.1, U5.1 (IN), U5.3 (EN), U2.2 (VSYS), U2.4 (VSYS) and 1 more in the pin evidence |
| 4 | VSYS | C8.1, C9.1, D1.A, D3.A, L1.P$2 (2), Q1.3 (D), R7.2, R9.1, U5.1 (IN), U5.3 (EN), U2.2 (VSYS), U2.4 (VSYS) and 1 more in the pin evidence |
| 6 | VSYS | C8.1, C9.1, D1.A, D3.A, L1.P$2 (2), Q1.3 (D), R7.2, R9.1, U5.1 (IN), U5.3 (EN), U2.2 (VSYS), U2.4 (VSYS) and 1 more in the pin evidence |
| 23 | V_BAT_BKUP | U2.23 (V_VAT_BKUP) |

## JP1 · Pi expansion

U1 carries HV_SCL/SDA. U7 carries SPI with CE0/1 and RXI/TXO. U6 drives GPIO. 3.3V_LOCAL, 5V and ground reach the row.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V_LOCAL | C2.1, C3.1, C4.1, C6.1, C11.1, C13.1, R3.2, SJ2.2, U5.5 (OUT), U6.16 (VCCB), U7.16 (VCCB) |
| 17 | 3.3V_LOCAL | C2.1, C3.1, C4.1, C6.1, C11.1, C13.1, R3.2, SJ2.2, U5.5 (OUT), U6.16 (VCCB), U7.16 (VCCB) |
| 2 | 5V | C10.1, C12.1, F1.2, R11.2, SJ1.1, U4.5 (EN), U4.7 (AVIN), U4.8 (PVIN) |
| 4 | 5V | C10.1, C12.1, F1.2, R11.2, SJ1.1, U4.5 (EN), U4.7 (AVIN), U4.8 (PVIN) |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.2, C13.2 and 27 more in the pin evidence |
| 5 | HV_SCL | R2.1, U1.6 (SCL2) |
| 3 | HV_SDA | R1.1, U1.5 (SDA2) |
| 24 | PI_CE0 | U7.13 (B6) |
| 26 | PI_CE1 | U7.12 (B7) |
| 7 | PI_GP4 | U6.20 (B1) |
| 11 | PI_GP17 | U6.19 (B2) |
| 12 | PI_GP18# | U6.18 (B3) |
| 15 | PI_GP22 | U6.17 (B4) |
| 16 | PI_GP23 | U6.14 (B5) |
| 18 | PI_GP24 | U6.13 (B6) |
| 22 | PI_GP25 | U6.12 (B7) |
| 13 | PI_GP27 | U6.11 (B8) |
| 21 | PI_MISO | U7.17 (B4) |
| 19 | PI_MOSI | U7.14 (B5) |
| 10 | PI_RXI | U7.19 (B2) |
| 23 | PI_SCLK | U7.18 (B3) |
| 8 | PI_TXO | U7.20 (B1) |
