# Block Template · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. J1 and J2 expose the stack without a peripheral.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | J1.12 (1.8V) |
| 10 | 3.3V | J1.10 (3.3V), J1.8 (3.3V) |
| 8 | 3.3V | J1.10 (3.3V), J1.8 (3.3V) |
| 14 | DCIN | J1.14 (DCIN) |
| 19 | FAULT | J1.19 (FAULT) |
| 69 | FW_RCVR | J1.69 (FW_RCVR) |
| 1 | GND | J1.1 (GND), J1.11 (GND), J1.13 (GND), J1.15 (GND), J1.5 (GND), J1.9 (GND) |
| 11 | GND | J1.1 (GND), J1.11 (GND), J1.13 (GND), J1.15 (GND), J1.5 (GND), J1.9 (GND) |
| 13 | GND | J1.1 (GND), J1.11 (GND), J1.13 (GND), J1.15 (GND), J1.5 (GND), J1.9 (GND) |
| 15 | GND | J1.1 (GND), J1.11 (GND), J1.13 (GND), J1.15 (GND), J1.5 (GND), J1.9 (GND) |
| 5 | GND | J1.1 (GND), J1.11 (GND), J1.13 (GND), J1.15 (GND), J1.5 (GND), J1.9 (GND) |
| 9 | GND | J1.1 (GND), J1.11 (GND), J1.13 (GND), J1.15 (GND), J1.5 (GND), J1.9 (GND) |
| 35 | GP12_PWM0 | J1.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | J1.33 (GP13_PWM1) |
| 48 | GP14 | J1.48 (GP14) |
| 42 | GP15 | J1.42 (GP15) |
| 41 | GP19_I2C_1_SCL | J1.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | J1.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | J1.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | J1.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | J1.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | J1.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | J1.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | J1.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | J1.24 (GP44) |
| 26 | GP45 | J1.26 (GP45) |
| 28 | GP46 | J1.28 (GP46) |
| 30 | GP47 | J1.30 (GP47) |
| 32 | GP48 | J1.32 (GP48) |
| 34 | GP49 | J1.34 (GP49) |
| 60 | GP77_SD_0_CD# | J1.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | J1.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | J1.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | J1.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | J1.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | J1.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | J1.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | J1.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | J1.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | J1.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | J1.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | J1.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | J1.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | J1.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | J1.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | J1.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | J1.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | J1.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | J1.27 (GP135_UART_2_TX) |
| 25 | GP165 | J1.25 (GP165) |
| 37 | GP182_PWM2 | J1.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | J1.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | J1.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | J1.67 (OSC_CLK_OUT_0) |
| 21 | PSW | J1.21 (PSW) |
| 17 | PWRBTN# | J1.17 (PWRBTN#) |
| 31 | RCVR_MODE | J1.31 (RCVR_MODE) |
| 36 | RESET_OUT# | J1.36 (RESET_OUT#) |
| 18 | USB_DN | J1.18 (USB_DN) |
| 16 | USB_DP | J1.16 (USB_DP) |
| 3 | USB_ID | J1.3 (USB_ID) |
| 20 | USB_VBUS | J1.20 (USB_VBUS) |
| 2 | VSYS | J1.2 (VSYS), J1.4 (VSYS), J1.6 (VSYS) |
| 4 | VSYS | J1.2 (VSYS), J1.4 (VSYS), J1.6 (VSYS) |
| 6 | VSYS | J1.2 (VSYS), J1.4 (VSYS), J1.6 (VSYS) |
| 23 | V_BAT_BKUP | J1.23 (V_VAT_BKUP) |
