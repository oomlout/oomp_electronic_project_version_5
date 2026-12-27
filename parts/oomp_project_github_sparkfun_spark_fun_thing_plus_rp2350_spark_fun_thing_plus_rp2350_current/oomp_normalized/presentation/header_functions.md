# SparkFun Thing Plus - RP2350 (Ding and Dent) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · SWD debug

SWCLK, SWDIO and GND only. No reset or target rail in this row.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BOOT0.1, BOOT0.2 (1), C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 59 more in the pin evidence |
| 1 | SWCLK | U1.24 (SWCLK) |
| 3 | SWDIO | U1.25 (SWDIO) |

## J1 · Thing Plus I/O

SCL and SDA reach J3. PICO, POCI and SCK share J6. RX, TX and LED_OUT are separate.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C2.1, C8.1, C9.1, C10.1, C11.1, C12.1, C14.1, C15.1, C16.1, C17.1, C21.1, C26.1 and 21 more in the pin evidence |
| 11 | EN | R7.2, U3.3 (EN) |
| 25 | GND | BOOT0.1, BOOT0.2 (1), C1.2, C2.2, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 59 more in the pin evidence |
| 21 | GPIO5 | U1.8 (GPIO5) |
| 20 | GPIO11 | U1.15 (GPIO11) |
| 19 | GPIO12 | U1.16 (GPIO12) |
| 9 | GPIO16 | U1.27 (GPIO16) |
| 8 | GPIO17 | U1.28 (GPIO17) |
| 7 | GPIO18 | U1.29 (GPIO18) |
| 6 | GPIO19 | U1.31 (GPIO19) |
| 5 | GPIO20 | U1.32 (GPIO20) |
| 4 | GPIO21 | U1.33 (GPIO21) |
| 3 | GPIO22 | U1.34 (GPIO22) |
| 24 | GPIO26/A0 | U1.40 (GPIO26/ADC0) |
| 23 | GPIO27/A1 | U1.41 (GPIO27/ADC1) |
| 22 | GPIO28/A2 | U1.42 (GPIO28/ADC2) |
| 13 | LED_OUT | U7.DO |
| 17 | PICO | J6.3 (CMD/SDI), U1.5 (GPIO3) |
| 16 | POCI | J6.7 (DAT0/SDO), U1.7 (GPIO4) |
| 15 | RX | U1.3 (GPIO1) |
| 18 | SCK | J6.5 (CLK/SCK), U1.4 (GPIO2) |
| 2 | SCL | J3.4, R5.1, U1.10 (GPIO7), U8.7 (SCL) |
| 1 | SDA | J3.3, R6.1, U1.9 (GPIO6), U8.8 (SDA) |
| 14 | TX | U1.2 (GPIO0) |
| 26 | VDDA | C22.1, R18.1, U1.44 (ADC_IOVDD), U1.46 (VREG_AVDD) |
| 12 | V_BATT | C6.1, C23.1, J2.2 (+), U4.3 (VIN1), U6.3 (VBAT), U8.2 (CELL), U8.3 (VDD) |
| 10 | V_USB | C5.1, J4.VBUS1 (VBUS), J4.VBUS2 (VBUS), R17.2, U4.6 (VIN2), U6.4 (VIN), U10.5 (VCC) |
| 28 | ~{RESET} | R12.1, RESET0.3 (2), RESET0.4 (2), U1.26 (RUN) |
