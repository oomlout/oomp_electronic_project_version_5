# Adafruit e Ink Feather Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check IC5 AXP803 value against AXP083 symbol and Q5 IRLML0100 against IRLML2060 before reuse.

## MS1 · SPI access

Access the synchronous serial bus · Exposes 3.3V, GND, H, I, J, K, MISO and more · connects to U4 23K256-I/SN / X1 MICROSD

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C15.2, C21.1, EINK1.15 (VDDIO), EINK1.16 (VCI), IC5.3 (VCC), JP1.15, L1.P$2 (2), R1.2, R6.2, R7.2, R8.2 and 3 more in the pin evidence |
| 4 | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, D2.C and 11 more in the pin evidence |
| 19 | H | JP2.8, SJ3.1 |
| 20 | I | JP2.7, SJ2.1 |
| 21 | J | JP2.6, SJ1.1 |
| 22 | K | JP2.5, SJ4.1 |
| 13 | MISO | JP1.4, U4.2 (MISO), X1.7 (DATA_OUT) |
| 12 | MOSI | EINK1.14 (SDIO), JP1.5, U4.5 (MOSI), X1.3 (DATA_IN) |
| 3 | Net-(MS1-AREF) | JP1.14 |
| 27 | Net-(MS1-EN) | JP3.2 |
| 23 | Net-(MS1-GPIO11) | JP2.4 |
| 24 | Net-(MS1-GPIO12) | JP2.3 |
| 25 | Net-(MS1-GPIO13) | JP2.2 |
| 5 | Net-(MS1-GPIOA0) | JP1.12 |
| 6 | Net-(MS1-GPIOA1) | JP1.11 |
| 7 | Net-(MS1-GPIOA2) | JP1.10 |
| 8 | Net-(MS1-GPIOA3) | JP1.9 |
| 9 | Net-(MS1-GPIOA4) | JP1.8 |
| 10 | Net-(MS1-GPIOA5) | JP1.7 |
| 14 | Net-(MS1-GPIORX) | JP1.3 |
| 18 | Net-(MS1-GPIOSCL) | JP2.9 |
| 17 | Net-(MS1-GPIOSDA) | JP2.10 |
| 15 | Net-(MS1-GPIOTX) | JP1.2 |
| 16 | Net-(MS1-NC) | JP1.1 |
| 26 | Net-(MS1-USB) | JP2.1 |
| 28 | Net-(MS1-VBAT) | JP3.1 |
| 1 | RESET | JP1.16, SJ5.2, SW1.B (S), SW1.B' (S1) |
| 11 | SCLK | EINK1.13 (SCK), JP1.6, U4.6 (SCLK), X1.5 (SCLK) |

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes H, I, J, K · connects to SJ3 SOLDERJUMPER_CLOSED / SJ2 SOLDERJUMPER_CLOSED

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | H | MS1.19 (GPIO5), SJ3.1 |
| 7 | I | MS1.20 (GPIO6), SJ2.1 |
| 6 | J | MS1.21 (GPIO9), SJ1.1 |
| 5 | K | MS1.22 (GPIO10), SJ4.1 |
| 4 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 3 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 2 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 9 | Net-(MS1-GPIOSCL) | MS1.18 (GPIOSCL) |
| 10 | Net-(MS1-GPIOSDA) | MS1.17 (GPIOSDA) |
| 1 | Net-(MS1-USB) | MS1.26 (USB) |

## JP1 · SPI access

Access the synchronous serial bus · Exposes 3.3V, GND, MISO, MOSI, RESET, SCLK · connects to U4 23K256-I/SN / X1 MICROSD

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C15.2, C21.1, EINK1.15 (VDDIO), EINK1.16 (VCI), IC5.3 (VCC), L1.P$2 (2), MS1.2 (3V), R1.2, R6.2, R7.2, R8.2 and 3 more in the pin evidence |
| 13 | GND | C1.2, C2.1, C3.2, C4.2, C6.1, C15.1, C16.1, C21.2, C22.1, C23.1, C24.1, D2.C and 11 more in the pin evidence |
| 4 | MISO | MS1.13 (GPIOMISO), U4.2 (MISO), X1.7 (DATA_OUT) |
| 5 | MOSI | EINK1.14 (SDIO), MS1.12 (GPIOMOSI), U4.5 (MOSI), X1.3 (DATA_IN) |
| 14 | Net-(MS1-AREF) | MS1.3 (AREF) |
| 12 | Net-(MS1-GPIOA0) | MS1.5 (GPIOA0) |
| 11 | Net-(MS1-GPIOA1) | MS1.6 (GPIOA1) |
| 10 | Net-(MS1-GPIOA2) | MS1.7 (GPIOA2) |
| 9 | Net-(MS1-GPIOA3) | MS1.8 (GPIOA3) |
| 8 | Net-(MS1-GPIOA4) | MS1.9 (GPIOA4) |
| 7 | Net-(MS1-GPIOA5) | MS1.10 (GPIOA5) |
| 3 | Net-(MS1-GPIORX) | MS1.14 (GPIORX) |
| 2 | Net-(MS1-GPIOTX) | MS1.15 (GPIOTX) |
| 1 | Net-(MS1-NC) | MS1.16 (NC) |
| 16 | RESET | MS1.1 (~{RESET}), SJ5.2, SW1.B (S), SW1.B' (S1) |
| 6 | SCLK | EINK1.13 (SCK), MS1.11 (GPIOSCK), U4.6 (SCLK), X1.5 (SCLK) |

## JP3 · Feather battery and enable

These contacts repeat MS1 VBAT and EN.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(MS1-EN) | MS1.27 (EN) |
| 1 | Net-(MS1-VBAT) | MS1.28 (VBAT) |
