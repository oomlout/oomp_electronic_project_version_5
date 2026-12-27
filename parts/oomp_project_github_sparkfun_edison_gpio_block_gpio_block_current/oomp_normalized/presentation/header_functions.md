# GPIO Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · UART and PWM row

U4 translates UART1 TX/RX and RTS/CTS plus PWM0-3 labelled lines. Reference selected by SJ1. 1.8V and 3.3V exposed.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 1.8V | C1.2, C3.2, U1.5 (VCCA), U1.6 (OE), U4.5 (VCCA), U4.6 (OE), U2.12 (1.8V), U3.12 (1.8V) |
| 10 | 3.3V | C2.2, SJ1.3, U2.10 (3.3V), U2.8 (3.3V), U3.10 (3.3V), U3.8 (3.3V) |
| 8 | Net-(U4-B1) | U4.20 (B1) |
| 7 | Net-(U4-B2) | U4.19 (B2) |
| 6 | Net-(U4-B3) | U4.18 (B3) |
| 5 | Net-(U4-B4) | U4.17 (B4) |
| 4 | Net-(U4-B5) | U4.14 (B5) |
| 3 | Net-(U4-B6) | U4.13 (B6) |
| 2 | Net-(U4-B7) | U4.12 (B7) |
| 1 | Net-(U4-B8) | U4.11 (B8) |

## JP2 · GPIO row

U1 translates GP14/15 and GP44-49 at the SJ1 reference. Includes VSYS and ground.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND), U2.5 (GND) and 7 more in the pin evidence |
| 1 | Net-(U1-B1) | U1.20 (B1) |
| 2 | Net-(U1-B2) | U1.19 (B2) |
| 3 | Net-(U1-B3) | U1.18 (B3) |
| 4 | Net-(U1-B4) | U1.17 (B4) |
| 5 | Net-(U1-B5) | U1.14 (B5) |
| 6 | Net-(U1-B6) | U1.13 (B6) |
| 7 | Net-(U1-B7) | U1.12 (B7) |
| 8 | Net-(U1-B8) | U1.11 (B8) |
| 9 | VSYS | C4.2, SJ1.1, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS), U3.2 (VSYS), U3.4 (VSYS), U3.6 (VSYS) |

## U3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. U1 and U4 translate GP and UART1 contacts.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C1.2, C3.2, JP1.9, U1.5 (VCCA), U1.6 (OE), U4.5 (VCCA), U4.6 (OE), U2.12 (1.8V) |
| 10 | 3.3V | C2.2, JP1.10, SJ1.3, U2.10 (3.3V), U2.8 (3.3V) |
| 8 | 3.3V | C2.2, JP1.10, SJ1.3, U2.10 (3.3V), U2.8 (3.3V) |
| 14 | DCIN | U2.14 (DCIN) |
| 19 | FAULT | U2.19 (FAULT) |
| 69 | FW_RCVR | U2.69 (FW_RCVR) |
| 1 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.10, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND) and 2 more in the pin evidence |
| 11 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.10, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND) and 2 more in the pin evidence |
| 13 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.10, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND) and 2 more in the pin evidence |
| 15 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.10, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND) and 2 more in the pin evidence |
| 5 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.10, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND) and 2 more in the pin evidence |
| 9 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.10, U1.15 (GND), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND), U2.15 (GND) and 2 more in the pin evidence |
| 35 | GP12_PWM0 | U4.9 (A7), U2.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | U4.10 (A8), U2.33 (GP13_PWM1) |
| 48 | GP14 | U1.1 (A1), U2.48 (GP14) |
| 42 | GP15 | U1.2 (A2), U2.42 (GP15) |
| 41 | GP19_I2C_1_SCL | U2.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | U2.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | U2.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | U2.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | U2.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | U2.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | U2.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | U2.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | U1.10 (A8), U2.24 (GP44) |
| 26 | GP45 | U1.9 (A7), U2.26 (GP45) |
| 28 | GP46 | U1.8 (A6), U2.28 (GP46) |
| 30 | GP47 | U1.7 (A5), U2.30 (GP47) |
| 32 | GP48 | U1.4 (A4), U2.32 (GP48) |
| 34 | GP49 | U1.3 (A3), U2.34 (GP49) |
| 60 | GP77_SD_0_CD# | U2.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | U2.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | U2.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | U2.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | U2.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | U2.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | U2.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | U2.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | U2.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | U2.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | U2.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | U2.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | U2.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | U4.4 (A4), U2.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | U4.3 (A3), U2.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | U4.2 (A2), U2.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | U4.1 (A1), U2.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | U2.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | U2.27 (GP135_UART_2_TX) |
| 25 | GP165 | U2.25 (GP165) |
| 37 | GP182_PWM2 | U4.8 (A6), U2.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | U4.7 (A5), U2.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | U2.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | U2.67 (OSC_CLK_OUT_0) |
| 21 | PSW | U2.21 (PSW) |
| 17 | PWRBTN# | U2.17 (PWRBTN#) |
| 31 | RCVR_MODE | U2.31 (RCVR_MODE) |
| 36 | RESET_OUT# | U2.36 (RESET_OUT#) |
| 18 | USB_DN | U2.18 (USB_DN) |
| 16 | USB_DP | U2.16 (USB_DP) |
| 3 | USB_ID | U2.3 (USB_ID) |
| 20 | USB_VBUS | U2.20 (USB_VBUS) |
| 2 | VSYS | C4.2, JP2.9, SJ1.1, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 4 | VSYS | C4.2, JP2.9, SJ1.1, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 6 | VSYS | C4.2, JP2.9, SJ1.1, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 23 | V_BAT_BKUP | U2.23 (V_VAT_BKUP) |
