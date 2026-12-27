# ESP32S3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · DevKitC expansion

GPIO43 and GPIO44 share U3 serial. USB2 shares J2. GPIO0 and EN reach boot and reset circuitry. Verify VBUS.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/esp32`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3.3V | C5.1, C7.1, C10.1, R1.1, U1.2 (3V3), U5.2 (VO) |
| 2 | +3.3V | C5.1, C7.1, C10.1, R1.1, U1.2 (3V3), U5.2 (VO) |
| 3 | /EN | C4.1, C8.1, Q1.2 (C), R1.2, SW1.2, U1.3 (EN) |
| 31 | /GPIO0 | C9.1, Q2.2 (C), SW2.2, U1.27 (GPIO0/BOOT) |
| 41 | /GPIO1 | U1.39 (GPIO1/TOUCH1/ADC1_CH0) |
| 40 | /GPIO2 | U1.38 (GPIO2/TOUCH2/ADC1_CH1) |
| 13 | /GPIO3 | U1.15 (GPIO3/TOUCH3/ADC1_CH2) |
| 4 | /GPIO4 | U1.4 (GPIO4/TOUCH4/ADC1_CH3) |
| 5 | /GPIO5 | U1.5 (GPIO5/TOUCH5/ADC1_CH4) |
| 6 | /GPIO6 | U1.6 (GPIO6/TOUCH6/ADC1_CH5) |
| 7 | /GPIO7 | U1.7 (GPIO7/TOUCH7/ADC1_CH6) |
| 12 | /GPIO8 | U1.12 (GPIO8/TOUCH8/ADC1_CH7/SUBSPICS1) |
| 15 | /GPIO9 | U1.17 (GPIO9/TOUCH9/ADC1_CH8/FSPIHD/SUBSPIHD) |
| 16 | /GPIO10 | U1.18 (GPIO10/TOUCH10/ADC1_CH9/FSPICS0/FSPIIO4/SUBSPICS0) |
| 17 | /GPIO11 | U1.19 (GPIO11/TOUCH11/ADC2_CH0/FSPID/FSPIIO5/SUBSPID) |
| 18 | /GPIO12 | U1.20 (GPIO12/TOUCH12/ADC2_CH1/FSPICLK/FSPIIO6/SUBSPICLK) |
| 19 | /GPIO13 | U1.21 (GPIO13/TOUCH13/ADC2_CH2/FSPIQ/FSPIIO7/SUBSPIQ) |
| 20 | /GPIO14 | U1.22 (GPIO14/TOUCH14/ADC2_CH3/FSPIWP/FSPIDQS/SUBSPIWP) |
| 8 | /GPIO15 | U1.8 (GPIO15/U0RTS/ADC2_CH4/XTAL_32K_P) |
| 9 | /GPIO16 | U1.9 (GPIO16/U0CTS/ADC2_CH5/XTAL_32K_NH5) |
| 10 | /GPIO17 | U1.10 (GPIO17/U1TXD/ADC2_CH6) |
| 11 | /GPIO18 | U1.11 (GPIO18/U1RXD/ADC2_CH7/CLK_OUT3) |
| 27 | /GPIO21 | U1.23 (GPIO21) |
| 32 | /GPIO35 | U1.28 (SPIIO6/GPIO35/FSPID/SUBSPID) |
| 33 | /GPIO36 | U1.29 (SPIIO7/GPIO36/FSPICLK/SUBSPICLK) |
| 34 | /GPIO37 | U1.30 (SPIDQS/GPIO37/FSPIQ/SUBSPIQ) |
| 35 | /GPIO38 | R9.2, U1.31 (GPIO38/FSPIWP/SUBSPIWP) |
| 36 | /GPIO39 | U1.32 (MTCK/GPIO39/CLK_OUT3/SUBSPICS1) |
| 37 | /GPIO40 | U1.33 (MTDO/GPIO40/CLK_OUT2) |
| 38 | /GPIO41 | U1.34 (MTDI/GPIO41/CLK_OUT1) |
| 39 | /GPIO42 | U1.35 (MTMS/GPIO42) |
| 43 | /GPIO43 | U1.37 (U0TXD/GPIO43/CLK_OUT1), U3.25 (RXD) |
| 42 | /GPIO44 | U1.36 (U0RXD/GPIO44/CLK_OUT2), U3.26 (TXD) |
| 30 | /GPIO45 | U1.26 (GPIO45) |
| 14 | /GPIO46 | U1.16 (GPIO46) |
| 28 | /GPIO47 | U1.24 (GPIO47/SPICLK_P/SUBSPICLK_P_DIFF) |
| 29 | /GPIO48 | U1.25 (GPIO48/SPICLK_N/SUBSPICLK_N_DIFF) |
| 26 | /USB2_D+ | J2.A6 (D+), J2.B6 (D+), U1.14 (GPIO20/U1CTS/ADC2_CH9/CLK_OUT1/USB_D+) |
| 25 | /USB2_D- | J2.A7 (D-), J2.B7 (D-), U1.13 (GPIO19/U1RTS/ADC2_CH8/CLK_OUT2/USB_D-) |
| 22 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (K), D4.1 (K) and 23 more in the pin evidence |
| 23 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (K), D4.1 (K) and 23 more in the pin evidence |
| 24 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (K), D4.1 (K) and 23 more in the pin evidence |
| 44 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (K), D4.1 (K) and 23 more in the pin evidence |
| 21 | VBUS | C1.1, C2.1, C6.1, D2.1 (K), D3.1 (K), R6.2, R11.2, U3.7 (VREGIN), U3.8 (VBUS), U5.3 (VI) |
