# Adafruit WICED Wi Fi Feather · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I2C, SWDIO and SPI3

B6/B7 expose I2C. SWDIO pairs with JP2. B4/B5 reach the flash bus with DFU/SCK3 on JP1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A4/CS | SJ2.2, U1.22 (ST_SPI_SS/PA4) |
| 8 | A15 | R7.1, U1.43 (ST_JTAG_TDI/PA15) |
| 7 | B4/MISO3 | U1.42 (ST_JTAG_TRSTN/PB4), U4.2 (MISO) |
| 4 | B5/MOSI3 | U1.3 (ST_GPIO_5/PB5), U4.5 (MOSI) |
| 11 | B6/SCL | U1.5 (ST_GPIO_3/PB6) |
| 12 | B7/SDA | U1.4 (ST_GPIO_4/PB7) |
| 10 | C5 | U1.54 (ST_GPIO_8/PC5) |
| 9 | C7 | U1.53 (ST_GPIO_9/PC7) |
| 2 | EN | R4.1, U2.3 (EN) |
| 5 | SWDIO | U1.44 (ST_JTAG_TMS/PA13) |
| 1 | VBAT | C3.1, D1.A, R3.1, U3.3 (VBAT), X1.2 |
| 3 | VBUS | C6.1, CHG0.A, D1.C, R4.2, U2.1 (IN), U3.4 (VDD), X3.VBUS |

## JP1 · SPI access + UART serial

Exposes +3V3, A0/WAKEUP, A1/ADC1, A2/ADC2, A3/ADC3, A5/SCK1, A6/MISO1 and more · connects to U1 USI_WM-N-BM-09 / SW1 SWITCH_TACT_SMT4.6X2.8

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C1.1, C2.1, C5.1, C7.1, C8.1, C10.1, R1.2, U1.19 (VDD_WIFI), U1.20 (VDD_WIFI), U1.46 (VDD_3V3), U1.47 (VDD_3V3), U1.49 (VDDIO_WIFI) and 4 more in the pin evidence |
| 12 | A0/WAKEUP | U1.27 (ST_WKUP/PA0) |
| 7 | A1/ADC1 | SJ1.1, U1.8 (ST_GPIO_0/PA1) |
| 8 | A2/ADC2 | U1.7 (ST_GPIO_1/PA2) |
| 9 | A3/ADC3 | U1.6 (ST_GPIO_2/PA3) |
| 6 | A5/SCK1 | U1.24 (ST_SPI_SCK/PA5) |
| 4 | A6/MISO1 | U1.25 (ST_SPI_MISO/PA6) |
| 5 | A7/MOSI1 | U1.23 (ST_SPI_MOSI/PA7) |
| 2 | A9/TXD | U1.39 (ST_UART_TX/PA9) |
| 3 | A10/RXD | U1.38 (ST_UART_RX/PA10) |
| 10 | C2/ADC12 | U1.2 (ST_GPIO_6/PC2) |
| 11 | C3/ADC13 | U1.1 (ST_GPIO_7/PC3) |
| 1 | DFU/SCK3 | U1.41 (ST_JTAG_TDO/PB3), U4.6 (SCK) |
| 13 | GND | C1.2, C2.2, C3.2, C5.2, C6.2, C7.2, C8.2, C10.2, L0.C, R6.2, R8.2, SW1.B (S) and 36 more in the pin evidence |
| 14 | VRTC | U1.28 (ST_VBAT) |
| 16 | ~{RESET} | SW1.A (P), SW1.A' (P1), U1.26 (~{ST_RST}) |

## JP2 · SWD clock

SWCLK reaches the module clock pin. The SWDIO contact is on JP3.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SWCLK | U1.40 (ST_JTAG_TCK/PA14) |
