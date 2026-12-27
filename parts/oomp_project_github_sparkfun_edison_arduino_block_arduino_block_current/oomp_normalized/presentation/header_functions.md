# arduino block · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · FTDI programming

Serial TX and RX cross to U4. DTR reaches RESET via C2. VCC and ground included.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ARD_DTR | C2.2, U5.13 (B1) |
| 3 | ARD_RX | JP3.2, U4.30 (PD0(RXD)), U5.12 (B2) |
| 2 | ARD_TX | JP3.1, U4.31 (PD1(TXD)), U5.11 (B3) |
| 5 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP2.2, JP3.4, R11.1, S1.1 and 18 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP2.2, JP3.4, R11.1, S1.1 and 18 more in the pin evidence |
| 4 | VCC | C3.2, C4.2, C10.1, C13.A (+), JP2.4, LED1.A, R2.2, U1.5 (OUT), U4.18 (AVCC), U4.4 (VCC), U4.6 (VCC), U5.14 (VCCB) |

## JP4 · ADC pair

U4 analog channels A4 and A5 connect here.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | U4.27 (PC4(ADC4/SDA)) |
| 2 | A5 | U4.28 (PC5(ADC5/SCL)) |

## JP5 · ADC pair

U4 analog channels A6 and A7 connect here.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U4.19 (ADC6) |
| 2 | A7 | U4.22 (ADC7) |

## JP2 · Analog and SPI

U4 A0-3, D10 and MISO/MOSI/SCK accompany reset, VIN, VCC and ground.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | U4.23 (PC0(ADC0)) |
| 7 | A1 | U4.24 (PC1(ADC1)) |
| 6 | A2 | U4.25 (PC2(ADC2)) |
| 5 | A3 | U4.26 (PC3(ADC3)) |
| 12 | D10 | U4.14 (PB2(SS/OC1B)) |
| 2 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP3.4, R11.1 and 19 more in the pin evidence |
| 10 | MISO | U4.16 (PB4(MISO)) |
| 11 | MOSI | U4.15 (PB3(MOSI/OC2)) |
| 3 | RESET | C2.1, JP3.3, R2.1, S1.2, U4.29 (PC6(/RESET)) |
| 9 | SCK | R6.1, U4.17 (PB5(SCK)) |
| 4 | VCC | C3.2, C4.2, C10.1, C13.A (+), JP1.4 (VCC), LED1.A, R2.2, U1.5 (OUT), U4.18 (AVCC), U4.4 (VCC), U4.6 (VCC), U5.14 (VCCB) |
| 1 | VIN | C19.A (+), SJ4.2, U1.1 (IN), U1.3 (EN) |

## JP3 · Serial and GPIO

U4 D2-9 and ARD_RX/TX with reset and ground. U5 shares the UART.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ARD_RX | JP1.3 (TXO), U4.30 (PD0(RXD)), U5.12 (B2) |
| 1 | ARD_TX | JP1.2 (RXI), U4.31 (PD1(TXD)), U5.11 (B3) |
| 5 | D2 | U4.32 (PD2(INT0)) |
| 6 | D3 | U4.1 (PD3(INT1)) |
| 7 | D4 | U4.2 (PD4(XCK/T0)) |
| 8 | D5 | U4.9 (PD5(T1)) |
| 9 | D6 | U4.10 (PD6(AIN0)) |
| 10 | D7 | U4.11 (PD7(AIN1)) |
| 11 | D8 | U4.12 (PB0(ICP)) |
| 12 | D9 | U4.13 (PB1(OC1A)) |
| 4 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, R11.1 and 19 more in the pin evidence |
| 3 | RESET | C2.1, JP2.3, R2.1, S1.2, U4.29 (PC6(/RESET)) |

## U3 · Edison expansion stack

Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. UART and reset options reach U5.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header/edison`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 1.8V | C5.2, U5.1 (VCCA), U5.8 (OE), U2.12 (1.8V) |
| 10 | 3.3V | U2.10 (3.3V), U2.8 (3.3V) |
| 8 | 3.3V | U2.10 (3.3V), U2.8 (3.3V) |
| 14 | DCIN | SJ5.1, U2.14 (DCIN) |
| 19 | FAULT | U2.19 (FAULT) |
| 69 | FW_RCVR | U2.69 (FW_RCVR) |
| 1 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, JP3.4 and 14 more in the pin evidence |
| 11 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, JP3.4 and 14 more in the pin evidence |
| 13 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, JP3.4 and 14 more in the pin evidence |
| 15 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, JP3.4 and 14 more in the pin evidence |
| 5 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, JP3.4 and 14 more in the pin evidence |
| 9 | GND | C1.1, C3.1, C4.1, C5.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP2.2, JP3.4 and 14 more in the pin evidence |
| 35 | GP12_PWM0 | U2.35 (GP12_PWM0) |
| 33 | GP13_PWM1 | U2.33 (GP13_PWM1) |
| 48 | GP14 | U2.48 (GP14) |
| 42 | GP15 | U2.42 (GP15) |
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
| 30 | GP47 | U2.30 (GP47) |
| 32 | GP48 | U2.32 (GP48) |
| 34 | GP49 | U2.34 (GP49) |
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
| 63 | GP129_UART_1_RTS | SJ3.3, U2.63 (GP129_UART_1_RTS) |
| 61 | GP130_UART_1_RX | SJ2.3, U2.61 (GP130_UART_1_RX) |
| 46 | GP131_UART_1_TX | SJ1.3, U2.46 (GP131_UART_1_TX) |
| 22 | GP134_UART_2_RX | SJ2.1, U2.22 (GP134_UART_2_RX) |
| 27 | GP135_UART_2_TX | SJ1.1, U2.27 (GP135_UART_2_TX) |
| 25 | GP165 | SJ3.1, U2.25 (GP165) |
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
| 2 | VSYS | SJ4.1, SJ5.2, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 4 | VSYS | SJ4.1, SJ5.2, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 6 | VSYS | SJ4.1, SJ5.2, U2.2 (VSYS), U2.4 (VSYS), U2.6 (VSYS) |
| 23 | V_BAT_BKUP | U2.23 (V_VAT_BKUP) |
