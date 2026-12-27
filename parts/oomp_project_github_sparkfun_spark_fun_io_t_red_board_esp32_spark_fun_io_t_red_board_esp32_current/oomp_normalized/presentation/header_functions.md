# Spark Fun Io T Red Board ESP32 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J16 · Battery leads

GND to U1. V_BATT to U5.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 72 more in the pin evidence |
| 1 | V_BATT | C16.1, C17.1, JP2.2 (1), Q8.1 (E), Q9.3 (D), U5.3 (VBAT), U6.2 (CELL), U6.3 (VDD) |

## J4 · ESP32 JTAG

GPIO12/TDI, GPIO13/TCK, GPIO14/TMS and GPIO15/TDO reach U1. Verify links to other headers.

[Highlight B65](functional_blocks.html#B65) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | ESP32_GPIO12_TDI | TP1.1, U1.14 (POCI2/IOA12) |
| 4 | ESP32_GPIO13_TCK | TCK0.1, U1.16 (PICO2/IOA13) |
| 2 | ESP32_GPIO14_TMS | TMS0.1, U1.13 (SCK2/IOA14) |
| 6 | ESP32_GPIO15_TDO | U1.23 (CS2/IOA15) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 69 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 69 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 69 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 69 more in the pin evidence |
| 1 | unconnected-(J4-Pad1) | — |
| 10 | unconnected-(J4-Pad10) | — |

## J11 · ADC inputs

ADC0 and ADC3 through ADC7 are repeated on both rows.

[Highlight B66](functional_blocks.html#B66) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ESP32_ADC0 | J12.6, U1.4 (SENSOR_VP/IA36) |
| 5 | ESP32_ADC3 | J12.5, U1.5 (SENSOR_VN/IA39) |
| 2 | ESP32_ADC4 | J12.2, U1.8 (XTAL_P/IOA32) |
| 1 | ESP32_ADC5 | J12.1, U1.9 (XTAL_N/IOA33) |
| 4 | ESP32_ADC6 | J12.4, U1.6 (IA34) |
| 3 | ESP32_ADC7 | J12.3, U1.7 (IA35) |

## J12 · ADC inputs

ADC0 and ADC3 through ADC7 are repeated on both rows.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ESP32_ADC0 | J11.6, U1.4 (SENSOR_VP/IA36) |
| 5 | ESP32_ADC3 | J11.5, U1.5 (SENSOR_VN/IA39) |
| 2 | ESP32_ADC4 | J11.2, U1.8 (XTAL_P/IOA32) |
| 1 | ESP32_ADC5 | J11.1, U1.9 (XTAL_N/IOA33) |
| 4 | ESP32_ADC6 | J11.4, U1.6 (IA34) |
| 3 | ESP32_ADC7 | J11.3, U1.7 (IA35) |

## J7 · Serial I/O

RXD0 and TXD0 parallel the bridge path. Check GPIO13_HDR and GPIO14_HDR links.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ESP32_GPIO4 | !ALERT!0.2, J8.3, U1.26 (IOA4) |
| 4 | ESP32_GPIO13_HDR | J8.4, TCK0.2 |
| 5 | ESP32_GPIO14_HDR | J8.5, TMS0.2 |
| 6 | ESP32_GPIO16 | J8.6, SD_DET0.2, U1.27 (IO16) |
| 7 | ESP32_GPIO17 | J8.7, U1.28 (IO17) |
| 8 | ESP32_GPIO25 | J8.8, U1.10 (DAC1/IOA25) |
| 1 | ESP32_RXD0 | J8.1, LED_RX0.1, U1.34 (RX-IO3), U2.2 (TXO) |
| 2 | ESP32_TXD0 | J8.2, LED_TX0.1, U1.35 (TX-IO1), U2.3 (RXI) |

## J9 · Supply and LED

VIN, 5V and 3.3V are distinct. ESP32_EN and LED_DO share the rows.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J5.3 and 11 more in the pin evidence |
| 4 | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J5.3 and 11 more in the pin evidence |
| 5 | 5V | BYP0.2, C12.1, C18.1, F1.2, J10.5, U4.1 (IN), U4.3 (EN) |
| 3 | ESP32_EN | C1.1, J10.3, Q1.6 (C), R1.1, S1.3 (2), S1.4 (2), U1.3 (EN) |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 71 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 71 more in the pin evidence |
| 1 | LED_DO | J10.1, JP10.2 |
| 8 | VIN | C9.+, D1.C, J10.8, U3.3 (IN) |

## J10 · Supply and LED

VIN, 5V and 3.3V are distinct. ESP32_EN and LED_DO share the rows.

[Highlight B70](functional_blocks.html#B70) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J5.3 and 11 more in the pin evidence |
| 4 | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J5.3 and 11 more in the pin evidence |
| 5 | 5V | BYP0.2, C12.1, C18.1, F1.2, J9.5, U4.1 (IN), U4.3 (EN) |
| 3 | ESP32_EN | C1.1, J9.3, Q1.6 (C), R1.1, S1.3 (2), S1.4 (2), U1.3 (EN) |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 71 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 71 more in the pin evidence |
| 1 | LED_DO | J9.1, JP10.2 |
| 8 | VIN | C9.+, D1.C, J9.8, U3.3 (IN) |

## J8 · Serial I/O

RXD0 and TXD0 parallel the bridge path. Check GPIO13_HDR and GPIO14_HDR links.

[Highlight B71](functional_blocks.html#B71) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ESP32_GPIO4 | !ALERT!0.2, J7.3, U1.26 (IOA4) |
| 4 | ESP32_GPIO13_HDR | J7.4, TCK0.2 |
| 5 | ESP32_GPIO14_HDR | J7.5, TMS0.2 |
| 6 | ESP32_GPIO16 | J7.6, SD_DET0.2, U1.27 (IO16) |
| 7 | ESP32_GPIO17 | J7.7, U1.28 (IO17) |
| 8 | ESP32_GPIO25 | J7.8, U1.10 (DAC1/IOA25) |
| 1 | ESP32_RXD0 | J7.1, LED_RX0.1, U1.34 (RX-IO3), U2.2 (TXO) |
| 2 | ESP32_TXD0 | J7.2, LED_TX0.1, U1.35 (TX-IO1), U2.3 (RXI) |

## J6 · Shared buses

GPIO5 selects SPI with GPIO18, GPIO19 and GPIO23. SCL and SDA share the paired rows.

[Highlight B72](functional_blocks.html#B72) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3A | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J5.3 and 11 more in the pin evidence |
| 3B | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J5.3 and 11 more in the pin evidence |
| 8A | ESP32_GPIO5_~{CS} | J5.8, J15.2 (DAT3/~{CS}), U1.29 (CS3/IO5) |
| 8B | ESP32_GPIO5_~{CS} | J5.8, J15.2 (DAT3/~{CS}), U1.29 (CS3/IO5) |
| 5A | ESP32_GPIO18_SCK | D6.A, J5.5, J15.5 (CLK/SCK), U1.30 (SCK3/IO18) |
| 5B | ESP32_GPIO18_SCK | D6.A, J5.5, J15.5 (CLK/SCK), U1.30 (SCK3/IO18) |
| 6A | ESP32_GPIO19_POCI | J5.6, J15.7 (DAT0/SDO), U1.31 (POCI3/IO19) |
| 6B | ESP32_GPIO19_POCI | J5.6, J15.7 (DAT0/SDO), U1.31 (POCI3/IO19) |
| 7A | ESP32_GPIO23_PICO | J5.7, J15.3 (CMD/SDI), U1.37 (PICO3/IO23) |
| 7B | ESP32_GPIO23_PICO | J5.7, J15.3 (CMD/SDI), U1.37 (PICO3/IO23) |
| 10A | ESP32_GPIO26 | J5.10, U1.11 (DAC2/IOA26) |
| 10B | ESP32_GPIO26 | J5.10, U1.11 (DAC2/IOA26) |
| 9A | ESP32_GPIO27 | J5.9, U1.12 (IOA27) |
| 9B | ESP32_GPIO27 | J5.9, U1.12 (IOA27) |
| 1A | ESP32_SCL | J5.1, J13.4, R28.1, U1.36 (SCL/IO22), U6.7 (SCL) |
| 1B | ESP32_SCL | J5.1, J13.4, R28.1, U1.36 (SCL/IO22), U6.7 (SCL) |
| 2A | ESP32_SDA | J5.2, J13.3, R29.1, U1.33 (SDA/IO21), U6.8 (SDA) |
| 2B | ESP32_SDA | J5.2, J13.3, R29.1, U1.33 (SDA/IO21), U6.8 (SDA) |
| 4A | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 71 more in the pin evidence |
| 4B | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 71 more in the pin evidence |

## J5 · Shared buses

GPIO5 selects SPI with GPIO18, GPIO19 and GPIO23. SCL and SDA share the paired rows.

[Highlight B73](functional_blocks.html#B73) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, C3.1, C7.1, C13.1, C14.1, C19.1, D2.A, D3.A, D5.A, D7.VCC, I2C0.2, J6.3A (3) and 12 more in the pin evidence |
| 8 | ESP32_GPIO5_~{CS} | J6.8A (8), J6.8B (8), J15.2 (DAT3/~{CS}), U1.29 (CS3/IO5) |
| 5 | ESP32_GPIO18_SCK | D6.A, J6.5A (5), J6.5B (5), J15.5 (CLK/SCK), U1.30 (SCK3/IO18) |
| 6 | ESP32_GPIO19_POCI | J6.6A (6), J6.6B (6), J15.7 (DAT0/SDO), U1.31 (POCI3/IO19) |
| 7 | ESP32_GPIO23_PICO | J6.7A (7), J6.7B (7), J15.3 (CMD/SDI), U1.37 (PICO3/IO23) |
| 10 | ESP32_GPIO26 | J6.10A (10), J6.10B (10), U1.11 (DAC2/IOA26) |
| 9 | ESP32_GPIO27 | J6.9A (9), J6.9B (9), U1.12 (IOA27) |
| 1 | ESP32_SCL | J6.1A (1), J6.1B (1), J13.4, R28.1, U1.36 (SCL/IO22), U6.7 (SCL) |
| 2 | ESP32_SDA | J6.2A (2), J6.2B (2), J13.3, R29.1, U1.33 (SDA/IO21), U6.8 (SDA) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.-, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2 and 72 more in the pin evidence |
