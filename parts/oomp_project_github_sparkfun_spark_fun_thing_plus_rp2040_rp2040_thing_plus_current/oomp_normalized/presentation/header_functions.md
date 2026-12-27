# RP2040 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Thing Plus SPI

SPI0 clock and data, UART0, ADC0 to ADC3, AVDD, reset and WS2812_DO from U6.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, C4.1, C9.1, C17.1, C18.1, C20.1, C21.1, C22.1, C23.1, C27.1, C29.1 and 18 more in the pin evidence |
| 5 | ADC0 | U5.38 (GPIO26/ADC0) |
| 6 | ADC1 | U5.39 (GPIO27/ADC1) |
| 7 | ADC2 | U5.40 (GPIO28/ADC2) |
| 8 | ADC3 | U5.41 (GPIO29/ADC3) |
| 3 | AVDD | C28.1, R7.1, U5.43 (ADC_VDD) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C7.2, C8.2, C9.2, C10.2, C16.1, C17.2, C18.2 and 39 more in the pin evidence |
| 13 | SPI0_CIPO | U5.6 (GPIO4) |
| 12 | SPI0_COPI | U5.5 (GPIO3) |
| 11 | SPI0_SCK | U5.4 (GPIO2) |
| 14 | UART0_RX | U5.3 (GPIO1) |
| 15 | UART0_TX | U5.2 (GPIO0) |
| 16 | WS2812_DO | U6.1 (DO) |
| 9 | unconnected-(J7-Pad9) | — |
| 10 | unconnected-(J7-Pad10) | — |
| 1 | !RESET! | J1.10 (~{RESET}), S2.3 (2), TP3.P$1 (1), U5.26 (RUN) |

## J1 · SWD debug

SWDCK, SWDIO and reset reach U5 alongside 3.3V and ground. SWO is open.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C4.1, C9.1, C17.1, C18.1, C20.1, C21.1, C22.1, C23.1, C27.1, C29.1 and 18 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C7.2, C8.2, C9.2, C10.2, C16.1, C17.2, C18.2 and 37 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C7.2, C8.2, C9.2, C10.2, C16.1, C17.2, C18.2 and 37 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C7.2, C8.2, C9.2, C10.2, C16.1, C17.2, C18.2 and 37 more in the pin evidence |
| 4 | SWDCK | TP1.P$1 (1), U5.24 (SWCLK) |
| 2 | SWDIO | TP2.P$1 (1), U5.25 (SWDIO) |
| 6 | unconnected-(J1-SWO-Pad6) | — |
| 10 | !RESET! | J7.1, S2.3 (2), TP3.P$1 (1), U5.26 (RUN) |

## J8 · Thing Plus I/O

I2C1_SCL/GPIO23 and I2C1_SDA with GPIO16 to GPIO22, EN, V_BATT and V_USB.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R16.1, U7.3 (EN) |
| 4 | GPIO16 | U5.27 (GPIO16) |
| 5 | GPIO17 | U5.28 (GPIO17) |
| 6 | GPIO18 | U5.29 (GPIO18) |
| 7 | GPIO19 | U5.30 (GPIO19) |
| 8 | GPIO20 | U5.31 (GPIO20) |
| 9 | GPIO21 | U5.32 (GPIO21) |
| 10 | GPIO22 | U5.34 (GPIO22) |
| 11 | I2C1_SCL/GPIO23 | J3.4, R10.1, U2.7 (SCL), U5.35 (GPIO23), U5.9 (GPIO7) |
| 12 | I2C1_SDA | J3.3, R17.1, U2.8 (SDA), U5.8 (GPIO6) |
| 1 | V_BATT | C1.1, C10.1, J4.2 (+), Q1.3 (D), U2.2 (CELL), U2.3 (VDD), U3.3 (VBAT) |
| 3 | V_USB | C7.1, D2.A, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), Q1.1 (G), R2.2, R15.2, U3.4 (VIN) |
