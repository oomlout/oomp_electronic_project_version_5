# Thing Plus ESP32 C6 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Thing Plus I/O

IO6 and IO7 parallel J4. IO18 to IO21 reach J5. IO16/TX, IO17/RX and LED_DO are separate.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C2.1, D1.A, I2C0.2, J4.2, Q2.2 (S), R1.2, R11.2, R13.2, R14.2, U1.2 (3V3), U2.5 (OUT) |
| 28 | ESP_EN | C5.1, R11.1, RESET0.3 (2), RESET0.4 (2), U1.3 (EN) |
| 25 | GND | BOOT0.1, BOOT0.2 (1), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D5.GND and 37 more in the pin evidence |
| 24 | IO0 | U1.8 (XTAL_32K_P/IO0) |
| 23 | IO1 | U1.9 (XTAL_32K_N/IO1) |
| 22 | IO2 | U1.27 (IO2) |
| 21 | IO3 | U1.26 (IO3) |
| 20 | IO4 | U1.4 (MTMS/LP_RX/IO4) |
| 19 | IO5 | U1.5 (MTDI/LP_TX/IO5) |
| 1 | IO6/SDA | J4.3, R6.1, U1.6 (MTCK/LP_SDA/IO6), U4.8 (SDA) |
| 2 | IO7/SCL | J4.4, R12.2, U1.7 (MTDO/LP_SCL/IO7), U4.7 (SCL) |
| 5 | IO8 | R1.1, U1.10 (IO8) |
| 13 | IO9/BOOT | BOOT0.3 (2), BOOT0.4 (2), C6.1, U1.15 (IO9) |
| 6 | IO10 | U1.11 (IO10) |
| 7 | IO11/~{ALRT} | ALRT0.2, U1.12 (IO11) |
| 3 | IO15/LP | LP0.1, U1.23 (IO15) |
| 14 | IO16/TX | U1.25 (TX0/IO16) |
| 15 | IO17/RX | U1.24 (RX0/IO17) |
| 9 | IO18/~{CS} | J5.2 (DAT3/~{CS}), U1.16 (SDIO_CMD/IO18) |
| 18 | IO19/SCK | J5.5 (CLK/SCK), U1.17 (SDIO_CLK/IO19) |
| 17 | IO20/PICO | J5.3 (CMD/SDI), U1.18 (SDIO_D0/IO20) |
| 16 | IO21/POCI | J5.7 (DAT0/SDO), U1.19 (SDIO_D1/IO21) |
| 8 | IO22/~{SD_DET} | SD_DET0.2, U1.20 (SDIO_D2/IO22) |
| 4 | IO23/STAT | D5.DI, U1.21 (SDIO_D3/IO23) |
| 26 | LED_DO | RGB0.1 |
| 11 | VREG_EN | R8.2, U2.3 (EN) |
| 12 | V_BATT | C4.1, C7.1, J3.2 (+), Q1.3 (D), U3.3 (VBAT), U4.2 (CELL), U4.3 (VDD) |
| 10 | V_USB | C3.1, D3.A, J2.VBUS1 (VBUS), J2.VBUS2 (VBUS), Q1.1 (G), R7.2, R9.2, U3.4 (VIN) |
