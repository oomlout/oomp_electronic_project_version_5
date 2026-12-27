# I2 C Breakout Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Translated I2C

HV_SCL/SDA reach PCA9306 with pull-ups to SJ1-selected VOUT. Includes ground.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C3.2, C4.2, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND), U$2.9 (GND) and 6 more in the pin evidence |
| 1 | HV_SCL | R2.1, U2.6 (SCL2) |
| 2 | HV_SDA | R1.1, U2.5 (SDA2) |
| 3 | VOUT | C2.1, R1.2, R2.2, R3.2, SJ1.2 |

## U$3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 branch to U2.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C1.1, R4.2, R5.2, U2.1 (VREF1), U$2.12 (1.8V) |
| 10 | 3.3V | U$2.10 (3.3V), U$2.8 (3.3V) |
| 8 | 3.3V | U$2.10 (3.3V), U$2.8 (3.3V) |
| 14 | DCIN | U$2.14 (DCIN) |
| 19 | FAULT | U$2.19 (FAULT) |
| 69 | FW_RCVR | U$2.69 (FW_RCVR) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, JP2.4, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND) and 1 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, JP2.4, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND) and 1 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, JP2.4, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND) and 1 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, JP2.4, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND) and 1 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, JP2.4, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND) and 1 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, JP2.4, U1.2 (GND), U2.4 (GND), U$2.1 (GND), U$2.11 (GND), U$2.13 (GND), U$2.15 (GND), U$2.5 (GND) and 1 more in the pin evidence |
| 35 | GP12_PWM0 | U$2.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | U$2.33 (GP13_PWM1) |
| 48 | GP14 | U$2.48 (GP14) |
| 42 | GP15 | U$2.42 (GP15) |
| 41 | GP19_I2C_1_SCL | R4.1, U2.2 (SCL1), U$2.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | R5.1, U2.3 (SDA1), U$2.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | U$2.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | U$2.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | U$2.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | U$2.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | U$2.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | U$2.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | U$2.24 (GP44) |
| 26 | GP45 | U$2.26 (GP45) |
| 28 | GP46 | U$2.28 (GP46) |
| 30 | GP47 | U$2.30 (GP47) |
| 32 | GP48 | U$2.32 (GP48) |
| 34 | GP49 | U$2.34 (GP49) |
| 60 | GP77_SD_0_CD# | U$2.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | U$2.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | U$2.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | U$2.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | U$2.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | U$2.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | U$2.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | U$2.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | U$2.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | U$2.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | U$2.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | U$2.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | U$2.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | U$2.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | U$2.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | U$2.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | U$2.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | U$2.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | U$2.27 (GP135_UART_2_TX) |
| 25 | GP165 | U$2.25 (GP165) |
| 37 | GP182_PWM2 | U$2.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | U$2.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | U$2.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | U$2.67 (OSC_CLK_OUT_0) |
| 21 | PSW | U$2.21 (PSW) |
| 17 | PWRBTN# | U$2.17 (PWRBTN#) |
| 31 | RCVR_MODE | U$2.31 (RCVR_MODE) |
| 36 | RESET_OUT# | U$2.36 (RESET_OUT#) |
| 18 | USB_DN | U$2.18 (USB_DN) |
| 16 | USB_DP | U$2.16 (USB_DP) |
| 3 | USB_ID | U$2.3 (USB_ID) |
| 20 | USB_VBUS | U$2.20 (USB_VBUS) |
| 2 | VSYS | C3.1, SJ1.1, U1.1 (IN), U1.3 (EN), U$2.2 (VSYS), U$2.4 (VSYS), U$2.6 (VSYS) |
| 4 | VSYS | C3.1, SJ1.1, U1.1 (IN), U1.3 (EN), U$2.2 (VSYS), U$2.4 (VSYS), U$2.6 (VSYS) |
| 6 | VSYS | C3.1, SJ1.1, U1.1 (IN), U1.3 (EN), U$2.2 (VSYS), U$2.4 (VSYS), U$2.6 (VSYS) |
| 23 | V_BAT_BKUP | U$2.23 (V_VAT_BKUP) |
