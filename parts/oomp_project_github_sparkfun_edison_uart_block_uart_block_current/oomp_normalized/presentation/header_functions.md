# UART Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Selectable UART

RXI/TXO pass via S2 to UART1 or UART2 on U1. VCC feeds U4. Two returns and one open pad.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.2, C2.2, C8.2, C10.2, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND), U4.6 (PG), U4.PAD and 12 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C8.2, C10.2, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND), U4.6 (PG), U4.PAD and 12 more in the pin evidence |
| 3 | RXI | S2.5 |
| 2 | TXO | S2.2 |
| 4 | VCC | C1.1, C10.1, R15.2, U1.14 (VCCB), U4.5 (EN), U4.7 (AVIN), U4.8 (PVIN) |
| 1 | unconnected-(JP2-Pad1) | — |

## U$3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP130/131 and GP134/135 feed the selector via U1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C2.1, U1.1 (VCCA), U1.8 (OE), E1.12 (1.8V) |
| 10 | 3.3V | E1.10 (3.3V), E1.8 (3.3V) |
| 8 | 3.3V | E1.10 (3.3V), E1.8 (3.3V) |
| 14 | DCIN | Q1.2 (S), E1.14 (DCIN) |
| 19 | FAULT | E1.19 (FAULT) |
| 69 | FW_RCVR | E1.69 (FW_RCVR) |
| 1 | GND | C1.2, C2.2, C8.2, C10.2, JP2.5, JP2.6, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND) and 8 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C8.2, C10.2, JP2.5, JP2.6, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND) and 8 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C8.2, C10.2, JP2.5, JP2.6, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND) and 8 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C8.2, C10.2, JP2.5, JP2.6, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND) and 8 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C8.2, C10.2, JP2.5, JP2.6, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND) and 8 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C8.2, C10.2, JP2.5, JP2.6, R14.1, S1.2, SJ3.1, U1.7 (GND), U4.1 (PGND), U4.3 (AGND) and 8 more in the pin evidence |
| 35 | GP12_PWM0 | E1.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | E1.33 (GP13_PWM1) |
| 48 | GP14 | E1.48 (GP14) |
| 42 | GP15 | E1.42 (GP15) |
| 41 | GP19_I2C_1_SCL | E1.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | E1.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | E1.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | E1.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | E1.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | E1.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | E1.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | E1.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | E1.24 (GP44) |
| 26 | GP45 | E1.26 (GP45) |
| 28 | GP46 | E1.28 (GP46) |
| 30 | GP47 | E1.30 (GP47) |
| 32 | GP48 | E1.32 (GP48) |
| 34 | GP49 | E1.34 (GP49) |
| 60 | GP77_SD_0_CD# | E1.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | E1.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | E1.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | E1.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | E1.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | E1.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | E1.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | E1.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | E1.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | E1.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | E1.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | E1.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | E1.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | E1.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | E1.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | U1.5 (A4), E1.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | U1.4 (A3), E1.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | U1.3 (A2), E1.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | U1.2 (A1), E1.27 (GP135_UART_2_TX) |
| 25 | GP165 | E1.25 (GP165) |
| 37 | GP182_PWM2 | E1.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | E1.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | E1.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | E1.67 (OSC_CLK_OUT_0) |
| 21 | PSW | E1.21 (PSW) |
| 17 | PWRBTN# | R9.1, E1.17 (PWRBTN#) |
| 31 | RCVR_MODE | E1.31 (RCVR_MODE) |
| 36 | RESET_OUT# | E1.36 (RESET_OUT#) |
| 18 | USB_DN | E1.18 (USB_DN) |
| 16 | USB_DP | E1.16 (USB_DP) |
| 3 | USB_ID | E1.3 (USB_ID) |
| 20 | USB_VBUS | E1.20 (USB_VBUS) |
| 2 | VSYS | C8.1, C9.1, D3.A, L1.P$2 (2), Q1.3 (D), R8.1, R13.2, E1.2 (VSYS), E1.4 (VSYS), E1.6 (VSYS) |
| 4 | VSYS | C8.1, C9.1, D3.A, L1.P$2 (2), Q1.3 (D), R8.1, R13.2, E1.2 (VSYS), E1.4 (VSYS), E1.6 (VSYS) |
| 6 | VSYS | C8.1, C9.1, D3.A, L1.P$2 (2), Q1.3 (D), R8.1, R13.2, E1.2 (VSYS), E1.4 (VSYS), E1.6 (VSYS) |
| 23 | V_BAT_BKUP | E1.23 (V_VAT_BKUP) |
