# ADC Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · ADC terminals

U1 AIN0-3 form two labelled differential pairs. Each has access to the U3 VREF supply and ground.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | A0+/AIN0 | U1.4 (AIN0) |
| 5 | A0-/AIN1 | U1.5 (AIN1) |
| 3 | A1+/AIN2 | U1.6 (AIN2) |
| 1 | A1-/AIN3 | U1.7 (AIN3) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND), JP2.11 (GND), JP2.13 (GND) and 9 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND), JP2.11 (GND), JP2.13 (GND) and 9 more in the pin evidence |
| 4 | VREF | R7.2, U3.5 (OUT) |
| 8 | VREF | R7.2, U3.5 (OUT) |

## JP3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 and GP27/28 reach SJ5 and SJ6.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C3.1, R4.2, R5.2, U2.1 (VREF1), JP2.12 (1.8V) |
| 10 | 3.3V | JP2.10 (3.3V), JP2.8 (3.3V) |
| 8 | 3.3V | JP2.10 (3.3V), JP2.8 (3.3V) |
| 14 | DCIN | JP2.14 (DCIN) |
| 19 | FAULT | JP2.19 (FAULT) |
| 69 | FW_RCVR | JP2.69 (FW_RCVR) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP1.6, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND) and 5 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP1.6, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND) and 5 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP1.6, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND) and 5 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP1.6, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND) and 5 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP1.6, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND) and 5 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP1.6, R6.1, U1.3 (VSS), U2.4 (GND), U3.2 (GND), JP2.1 (GND) and 5 more in the pin evidence |
| 35 | GP12_PWM0 | JP2.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | JP2.33 (GP13_PWM1) |
| 48 | GP14 | JP2.48 (GP14) |
| 42 | GP15 | JP2.42 (GP15) |
| 41 | GP19_I2C_1_SCL | SJ6.3, JP2.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | SJ5.3, JP2.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | SJ6.1, JP2.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | SJ5.1, JP2.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | JP2.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | JP2.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | JP2.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | JP2.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | JP2.24 (GP44) |
| 26 | GP45 | JP2.26 (GP45) |
| 28 | GP46 | JP2.28 (GP46) |
| 30 | GP47 | JP2.30 (GP47) |
| 32 | GP48 | JP2.32 (GP48) |
| 34 | GP49 | JP2.34 (GP49) |
| 60 | GP77_SD_0_CD# | JP2.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | JP2.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | JP2.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | JP2.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | JP2.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | JP2.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | JP2.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | JP2.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | JP2.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | JP2.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | JP2.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | JP2.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | JP2.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | JP2.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | JP2.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | JP2.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | JP2.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | JP2.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | JP2.27 (GP135_UART_2_TX) |
| 25 | GP165 | JP2.25 (GP165) |
| 37 | GP182_PWM2 | JP2.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | JP2.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | JP2.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | JP2.67 (OSC_CLK_OUT_0) |
| 21 | PSW | JP2.21 (PSW) |
| 17 | PWRBTN# | JP2.17 (PWRBTN#) |
| 31 | RCVR_MODE | JP2.31 (RCVR_MODE) |
| 36 | RESET_OUT# | JP2.36 (RESET_OUT#) |
| 18 | USB_DN | JP2.18 (USB_DN) |
| 16 | USB_DP | JP2.16 (USB_DP) |
| 3 | USB_ID | JP2.3 (USB_ID) |
| 20 | USB_VBUS | JP2.20 (USB_VBUS) |
| 2 | VSYS | C1.1, C2.1, C4.1, R1.2, R2.2, R3.2, SJ2.2, U1.8 (VDD), U3.1 (IN), U3.3 (EN), JP2.2 (VSYS), JP2.4 (VSYS) and 1 more in the pin evidence |
| 4 | VSYS | C1.1, C2.1, C4.1, R1.2, R2.2, R3.2, SJ2.2, U1.8 (VDD), U3.1 (IN), U3.3 (EN), JP2.2 (VSYS), JP2.4 (VSYS) and 1 more in the pin evidence |
| 6 | VSYS | C1.1, C2.1, C4.1, R1.2, R2.2, R3.2, SJ2.2, U1.8 (VDD), U3.1 (IN), U3.3 (EN), JP2.2 (VSYS), JP2.4 (VSYS) and 1 more in the pin evidence |
| 23 | V_BAT_BKUP | JP2.23 (V_VAT_BKUP) |
