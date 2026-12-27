# PWM Block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP9 · Channel supply

VCC and ground feed the eight output rows. Check D1 and SJ7 before external supply use.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP1 · PWM 0

Access U1 CH0 with R13 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH0 | R13.1, U1.6 (CH0) |
| 1 | GND | C1.2, C2.2, C3.2, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP2 · PWM 1

Access U1 CH1 with R12 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH1 | R12.1, U1.7 (CH1) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP3 · PWM 2

Access U1 CH2 with R11 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH2 | R11.1, U1.8 (CH2) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP4.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP4 · PWM 3

Access U1 CH3 with R10 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH3 | R10.1, U1.9 (CH3) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP3.2, JP5.2, JP6.2, JP7.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP5 · PWM 4

Access U1 CH4 with R9 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH4 | R9.1, U1.10 (CH4) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP6.1, JP7.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP3.2, JP4.2, JP6.2, JP7.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP6 · PWM 5

Access U1 CH5 with R8 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH5 | R8.1, U1.11 (CH5) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP7.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP7.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP7 · PWM 6

Access U1 CH6 with R7 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH6 | R7.1, U1.12 (CH6) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP8.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP8.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## JP8 · PWM 7

Access U1 CH7 with R6 to VCC, plus VCC and ground. Check the SJ7 supply path.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH7 | R6.1, U1.13 (CH7) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP9.1, R14.1 and 21 more in the pin evidence |
| 2 | VCC | JP1.2, JP2.2, JP3.2, JP4.2, JP5.2, JP6.2, JP7.2, JP9.2, R6.2, R7.2, R8.2, R9.2 and 5 more in the pin evidence |

## U4 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 reach U2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C3.1, R4.2, R5.2, U2.1 (VREF1), U3.12 (1.8V) |
| 10 | 3.3V | U3.10 (3.3V), U3.8 (3.3V) |
| 8 | 3.3V | U3.10 (3.3V), U3.8 (3.3V) |
| 14 | DCIN | U3.14 (DCIN) |
| 19 | FAULT | U3.19 (FAULT) |
| 69 | FW_RCVR | U3.69 (FW_RCVR) |
| 1 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 16 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 16 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 16 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 16 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 16 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, JP1.1, JP2.1, JP3.1, JP4.1, JP5.1, JP6.1, JP7.1, JP8.1, JP9.1 and 16 more in the pin evidence |
| 35 | GP12_PWM0 | U3.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | U3.33 (GP13_PWM1) |
| 48 | GP14 | U3.48 (GP14) |
| 42 | GP15 | U3.42 (GP15) |
| 41 | GP19_I2C_1_SCL | R4.1, U2.2 (SCL1), U3.41 (GP19_I2C_1_SCL) |
| 43 | GP20_I2C_1_SDA | R5.1, U2.3 (SDA1), U3.43 (GP20_I2C_1_SDA) |
| 45 | GP27_I2C_6_SCL | U3.45 (GP27_I2C_6_SCL) |
| 47 | GP28_I2C_6_SDA | U3.47 (GP28_I2C_6_SDA) |
| 52 | GP40_I2S_2_CLK | U3.52 (GP40_I2S_2_CLK) |
| 54 | GP41_I2S_2_FS | U3.54 (GP41_I2S_2_FS) |
| 50 | GP42_I2S_2_RXD | U3.50 (GP42_I2S_2_RXD) |
| 56 | GP43_I2S_2_TXD | U3.56 (GP43_I2S_2_TXD) |
| 24 | GP44 | U3.24 (GP44) |
| 26 | GP45 | U3.26 (GP45) |
| 28 | GP46 | U3.28 (GP46) |
| 30 | GP47 | U3.30 (GP47) |
| 32 | GP48 | U3.32 (GP48) |
| 34 | GP49 | U3.34 (GP49) |
| 60 | GP77_SD_0_CD# | U3.60 (GP77_SD_0_CD#) |
| 58 | GP78_SD_0_CLK | U3.58 (GP78_SD_0_CLK) |
| 62 | GP79_SD_0_CMD | U3.62 (GP79_SD_0_CMD) |
| 66 | GP80_SD_0_DAT0 | U3.66 (GP80_SD_0_DAT0) |
| 70 | GP81_SD_0_DAT1 | U3.70 (GP81_SD_0_DAT1) |
| 64 | GP82_SD_0_DAT2 | U3.64 (GP82_SD_0_DAT2) |
| 68 | GP83_SD_0_DAT3 | U3.68 (GP83_SD_0_DAT3) |
| 44 | GP84_SD_CLK_FB | U3.44 (GP84_SD_CLK_FB) |
| 55 | GP109_SPI_2_CLK | U3.55 (GP109_SPI_2_CLK) |
| 53 | GP110_SPI_2_FS0 | U3.53 (GP110_SPI_2_FS0) |
| 51 | GP111_SPI_2_FS1 | U3.51 (GP111_SPI_2_FS1) |
| 59 | GP114_SPI_2_RXD | U3.59 (GP114_SPI_2_RXD) |
| 57 | GP115_SPI_2_TXD | U3.57 (GP115_SPI_2_TXD) |
| 65 | GP128_UART_1_CTS | U3.65 (GP128_UART_1_CTS) |
| 63 | GP129_UART_1_RTS | U3.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | U3.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | U3.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | U3.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | U3.27 (GP135_UART_2_TX) |
| 25 | GP165 | U3.25 (GP165) |
| 37 | GP182_PWM2 | U3.37 (GP182_PWM2) |
| 39 | GP183_PWM3 | U3.39 (GP183_PWM3) |
| 7 | MSIC_SLP_CLK | U3.7 (MSIC_SLP_CLK) |
| 67 | OSC_CLK_OUT | U3.67 (OSC_CLK_OUT_0) |
| 21 | PSW | U3.21 (PSW) |
| 17 | PWRBTN# | U3.17 (PWRBTN#) |
| 31 | RCVR_MODE | U3.31 (RCVR_MODE) |
| 36 | RESET_OUT# | U3.36 (RESET_OUT#) |
| 18 | USB_DN | U3.18 (USB_DN) |
| 16 | USB_DP | U3.16 (USB_DP) |
| 3 | USB_ID | U3.3 (USB_ID) |
| 20 | USB_VBUS | U3.20 (USB_VBUS) |
| 2 | VSYS | C1.1, C2.1, D1.A, R1.2, R2.2, R3.2, SJ1.1, SJ2.1, SJ3.1, SJ4.1, SJ5.1, SJ6.1 and 4 more in the pin evidence |
| 4 | VSYS | C1.1, C2.1, D1.A, R1.2, R2.2, R3.2, SJ1.1, SJ2.1, SJ3.1, SJ4.1, SJ5.1, SJ6.1 and 4 more in the pin evidence |
| 6 | VSYS | C1.1, C2.1, D1.A, R1.2, R2.2, R3.2, SJ1.1, SJ2.1, SJ3.1, SJ4.1, SJ5.1, SJ6.1 and 4 more in the pin evidence |
| 23 | V_BAT_BKUP | U3.23 (V_VAT_BKUP) |
