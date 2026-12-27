# Spark Fun Wi Fi Shield DA16200 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Serial access

3.3V to MEAS0. GND to U1. U0RXI to U1. U0TXO to U1.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C3.1, C4.1, I2C0.2, J1.1 (VCC), J3.2, J4.8, JP1.2, MEAS0.1, MEAS0.3 (1), R1.2, R4.2 and 4 more in the pin evidence |
| 6 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, J1.3 (GND), J1.5 (GND), J1.9 (GNDDTCT), J3.1, J4.7 and 8 more in the pin evidence |
| 3 | U0RXI | U1.13 (UART_RXD) |
| 2 | U0TXO | U1.12 (UART_TXD) |
| 5 | unconnected-(J2-CTS-Pad5) | — |
| 1 | unconnected-(J2-DTR-Pad1) | — |

## J5 · GPIO access

HDR_GPIOA0 to HDR_GPIOA3 are selectable GPIO. Verify links to U1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | HDR_GPIOA0 | JP2.1 |
| 3 | HDR_GPIOA1 | JP3.1 |
| 2 | HDR_GPIOA2 | JP4.1 |
| 1 | HDR_GPIOA3 | JP5.1 |

## J4 · GPIO and wake

HDR_GPIOA6/A10 and GPIOC6 to GPIOC8 accompany HDR_RTC_WAKE2. Check jumper routing.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C2.1, C3.1, C4.1, I2C0.2, J1.1 (VCC), J2.4 (VCC), J3.2, JP1.2, MEAS0.1, MEAS0.3 (1), R1.2, R4.2 and 4 more in the pin evidence |
| 7 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, J1.3 (GND), J1.5 (GND), J1.9 (GNDDTCT), J2.6 (GND), J3.1 and 8 more in the pin evidence |
| 2 | HDR_GPIOA6 | R4.1, U1.27 (GPIOA6) |
| 3 | HDR_GPIOA10 | JP6.1 |
| 4 | HDR_GPIOC6 | U1.11 (GPIOC6) |
| 5 | HDR_GPIOC7 | U1.10 (GPIOC7) |
| 6 | HDR_GPIOC8 | U1.9 (GPIOC8) |
| 1 | HDR_RTC_WAKE2 | R3.2, U1.14 (RTC_WAKE_UP2) |

## B1 · Arduino host

ARD_SCL and ARD_SDA reach U1. SPI_CIPO, COPI, SCK and CS share routing options. Check hardware or software UART.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| D3 | ARD_GPIOA10 | JP6.3 |
| RX | ARD_HW_RX | S1.1 |
| TX | ARD_HW_TX | S1.4 |
| RES | ARD_RESET | S2.3 (2) |
| SCL | ARD_SCL | J3.4, R7.1, U1.24 (GPIOA9) |
| SDA | ARD_SDA | J3.3, R8.1, U1.25 (GPIOA8) |
| D8 | ARD_SW_RX | S1.3 |
| D9 | ARD_SW_TX | S1.6 |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.2, J1.3 (GND), J1.5 (GND), J1.9 (GNDDTCT), J2.6 (GND), J3.1, J4.7, R2.1, R3.1 and 6 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, J1.3 (GND), J1.5 (GND), J1.9 (GNDDTCT), J2.6 (GND), J3.1, J4.7, R2.1, R3.1 and 6 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, J1.3 (GND), J1.5 (GND), J1.9 (GNDDTCT), J2.6 (GND), J3.1, J4.7, R2.1, R3.1 and 6 more in the pin evidence |
| D7 | GPIOA7 | R5.1, S3.3 (2), U1.26 (GPIOA7) |
| D2 | GPIOA11 | U1.22 (GPIOA11) |
| 3.3V | Net-(B1-Pad3.3V) | MEAS0.2, MEAS0.4 (2) |
| D4 | RTC_PWR_KEY | C1.1, R1.1, U1.3 (RTC_PWR_KEY) |
| D5 | RTC_WAKE1 | R2.2, U1.4 (RTC_WAKE_UP) |
| D12 | SPI_CIPO | JP2.3 |
| D11 | SPI_COPI | JP3.3 |
| D10 | SPI_CS | JP4.3 |
| D13 | SPI_SCK | JP5.3 |
| D6 | unconnected-(B1-*D6-PadD6) | — |
| 5V | unconnected-(B1-Pad5V) | — |
| A0 | unconnected-(B1-PadA0) | — |
| A1 | unconnected-(B1-PadA1) | — |
| A2 | unconnected-(B1-PadA2) | — |
| A3 | unconnected-(B1-PadA3) | — |
| A4 | unconnected-(B1-PadA4) | — |
| A5 | unconnected-(B1-PadA5) | — |
| AREF | unconnected-(B1-PadAREF) | — |
| IOREF | unconnected-(B1-PadIOREF) | — |
| VIN | unconnected-(B1-PadVIN) | — |

## J1 · Debug pair

Only TCLK and TMS reach U1 alongside 3.3V and GND. A full JTAG chain is not established.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C4.1, I2C0.2, J2.4 (VCC), J3.2, J4.8, JP1.2, MEAS0.1, MEAS0.3 (1), R1.2, R4.2 and 4 more in the pin evidence |
| 3 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, J2.6 (GND), J3.1, J4.7, R2.1, R3.1 and 6 more in the pin evidence |
| 5 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, J2.6 (GND), J3.1, J4.7, R2.1, R3.1 and 6 more in the pin evidence |
| 9 | GND | B1.GND@0 (GND), B1.GND@1 (GND), B1.GND@2 (GND), C1.2, C2.2, C3.2, C4.2, J2.6 (GND), J3.1, J4.7, R2.1, R3.1 and 6 more in the pin evidence |
| 4 | TCLK | TP1.1, U1.8 (JTAG_TCLK) |
| 2 | TMS | U1.7 (JTAG_TMS) |
| 7 | unconnected-(J1-KEY-Pad7) | — |
| 8 | unconnected-(J1-NC/TDI-Pad8) | — |
| 6 | unconnected-(J1-SWO/TDO-Pad6) | — |
| 10 | unconnected-(J1-~{RESET}-Pad10) | — |
