# Dual H Bridge Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Motor supply

VIN and ground reach U1 motor power. Check SJ1 before using the VSYS feed.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.2, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND), U2.13 (GND) and 9 more in the pin evidence |
| 2 | VIN | C1.A (+), D1.C, U1.13 (VM2), U1.14 (VM3), U1.24 (VM1) |

## JP1 · Motor windings

Connect loads across A1/A2 and B1/B2 from U1. Each pair also feeds opposing LEDs.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | A1 | R1.2, U1.1 (A01), U1.2 (A01) |
| 3 | A2 | D3.C, D5.A, U1.5 (A02), U1.6 (A02) |
| 1 | B1 | R2.2, U1.11 (B01), U1.12 (B01) |
| 2 | B2 | D2.C, D4.A, U1.7 (B02), U1.8 (B02) |

## U3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. PWM0/1 and GPIO drive U4.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C3.1, U4.5 (VCCA), U4.6 (OE), U2.12 (1.8V) |
| 10 | 3.3V | U2.10 (3.3V), U2.8 (3.3V) |
| 8 | 3.3V | U2.10 (3.3V), U2.8 (3.3V) |
| 14 | DCIN | U2.14 (DCIN) |
| 19 | FAULT | U2.19 (FAULT) |
| 69 | FW_RCVR | U2.69 (FW_RCVR) |
| 1 | GND | C1.C (-), C2.2, C3.2, JP2.1, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND) and 4 more in the pin evidence |
| 11 | GND | C1.C (-), C2.2, C3.2, JP2.1, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND) and 4 more in the pin evidence |
| 13 | GND | C1.C (-), C2.2, C3.2, JP2.1, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND) and 4 more in the pin evidence |
| 15 | GND | C1.C (-), C2.2, C3.2, JP2.1, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND) and 4 more in the pin evidence |
| 5 | GND | C1.C (-), C2.2, C3.2, JP2.1, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND) and 4 more in the pin evidence |
| 9 | GND | C1.C (-), C2.2, C3.2, JP2.1, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2), U4.15 (GND), U2.1 (GND), U2.11 (GND) and 4 more in the pin evidence |
| 35 | GP12_PWM0 | U4.10 (A8), U2.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | U4.2 (A2), U2.33 (GP13_PWM1) |
| 48 | GP14 | U4.3 (A3), U2.48 (GP14) |
| 42 | GP15 | U4.4 (A4), U2.42 (GP15) |
| 41 | GP19_I2C_1_SCL | U2.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | U2.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | U2.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | U2.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | U2.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | U2.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | U2.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | U2.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | U2.24 (GP44) |
| 26 | GP45 | U2.26 (GP45) |
| 28 | GP46 | U2.28 (GP46) |
| 30 | GP47 | U4.9 (A7), U2.30 (GP47) |
| 32 | GP48 | U4.8 (A6), U2.32 (GP48) |
| 34 | GP49 | U4.7 (A5), U2.34 (GP49) |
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
| 65 | GP128_UART_1_CTS | U2.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | U2.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | U2.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | U2.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | U2.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | U2.27 (GP135_UART_2_TX) |
| 25 | GP165 | U2.25 (GP165) |
| 37 | GP182_PWM2 | U2.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | U2.39 (GP183_PWM3) |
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
| 2 | VSYS | C2.1, SJ1.1, U1.20 (VCC), U4.16 (VCCB), U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 4 | VSYS | C2.1, SJ1.1, U1.20 (VCC), U4.16 (VCCB), U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 6 | VSYS | C2.1, SJ1.1, U1.20 (VCC), U4.16 (VCCB), U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 23 | V_BAT_BKUP | U2.23 (V_VAT_BKUP) |
