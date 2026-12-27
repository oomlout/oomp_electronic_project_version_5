# Adafruit Feather STM32 F405 Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | U$3.38 (PC7/TIM3_CH2/TIM8_CH2/USART6_RX(5T)) |
| 9 | D6 | U$3.37 (PC6/TIM3_CH1/TIM_CH1/USART6_TX(5T)) |
| 8 | D9 | U$3.61 (PB8/TIM10_CH1/TIM4_CH3(5T)) |
| 7 | D10 | U$3.62 (PB9/TIM11_CH1/TIM4_CH4(5T)) |
| 6 | D11 | U$3.11 (PC3/ADC123_IN13(5T)) |
| 5 | D12 | U$3.10 (PC2/ADC123_IN12(5T)) |
| 4 | D13 | R7.1, U$3.9 (PC1/ADC123_IN11(5T)) |
| 2 | EN | R3.1, U2.3 (EN) |
| 11 | SCL | CONN1.4 (SCL), R1.2 (1), U$3.58 (PB6/I2C1_SCL/USART1_TX/TIM4_CH1(5T)) |
| 12 | SDA | CONN1.3 (SDA), R1.1, U$3.59 (PB7/I2C1_SDA/USART1_RX/TIM4_CH2(5T)) |
| 1 | VBAT | C3.1, Q3.3 (D), R9.8 (2), U3.3 (VBAT), X1.2 |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R9.6 (2), U3.4 (VDD), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. 

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | +3V3 | C4.1, C5.1, C7.1, C8.1, C10.1, C11.1, C14.1, C16.1, CONN1.2 (V+), FB2.1 (P$1), LED1.2 (VDD), R1.5 (2) and 16 more in the pin evidence |
| 15 | +3V3 | C4.1, C5.1, C7.1, C8.1, C10.1, C11.1, C14.1, C16.1, CONN1.2 (V+), FB2.1 (P$1), LED1.2 (VDD), R1.5 (2) and 16 more in the pin evidence |
| 12 | A0 | U$3.20 (PA4/ADC12_IN4) |
| 11 | A1 | U$3.21 (PA5/ADC12_IN5) |
| 10 | A2 | U$3.22 (PA6/ADC12_IN6(5T)) |
| 9 | A3 | U$3.23 (PA7/TIM1_CH1N/ADC12_IN7(FT)) |
| 8 | A4 | U$3.24 (PC4/ADC12_IN14) |
| 7 | A5 | U$3.25 (PC5/ADC12_IN15) |
| 1 | BOOT0 | R4.1, U$3.60 (BOOT0) |
| 13 | GND | C1.2, C2.5 (2), C2.6 (2), C2.7 (2), C2.8 (2), C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 40 more in the pin evidence |
| 4 | MISO | U$3.35 (PB14/SPI2_MISO(5T)) |
| 5 | MOSI | U$3.36 (PB15/SPI2_MOSI(5T)) |
| 3 | RX_D0 | R10.2, U$3.30 (PB11/I2C2_SDA(5T)) |
| 6 | SCK | U$3.34 (PB13/SPI2_SCK(5T)) |
| 2 | TX_D1 | U$3.29 (PB10/I2C2_SCL(5T)) |
| 16 | ~{RESET} | C1.1, SW1.A (P), SW1.A' (P1), U$3.7 (NRST), X3.10 (NRESET) |

## X3 · SWD programming

SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C4.1, C5.1, C7.1, C8.1, C10.1, C11.1, C14.1, C16.1, CONN1.2 (V+), FB2.1 (P$1), JP1.14, JP1.15 and 17 more in the pin evidence |
| 3 | GND | C1.2, C2.5 (2), C2.6 (2), C2.7 (2), C2.8 (2), C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 37 more in the pin evidence |
| 5 | GND | C1.2, C2.5 (2), C2.6 (2), C2.7 (2), C2.8 (2), C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 37 more in the pin evidence |
| 7 | GND | C1.2, C2.5 (2), C2.6 (2), C2.7 (2), C2.8 (2), C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 37 more in the pin evidence |
| 9 | GND | C1.2, C2.5 (2), C2.6 (2), C2.7 (2), C2.8 (2), C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2 and 37 more in the pin evidence |
| 4 | SWCLK | TP2.P$1, U$3.49 (PA14/JTCK-SWCLK(5T)) |
| 2 | SWDIO | TP1.P$1, U$3.46 (PA13/JTMS-SWDAT(5T)) |
| 6 | unconnected-(X3-SWO-Pad6) | — |
| 8 | unconnected-(X3-TDI-Pad8) | — |
| 10 | ~{RESET} | C1.1, JP1.16, SW1.A (P), SW1.A' (P1), U$3.7 (NRST) |
