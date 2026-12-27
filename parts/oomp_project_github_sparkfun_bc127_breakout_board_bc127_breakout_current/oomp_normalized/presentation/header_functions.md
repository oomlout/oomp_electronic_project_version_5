# BC127 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · Battery

V_BAT feeds D4 and the R11 sense path. GND returns to U1.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP3.11, JP4.5, JP5.1, U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 4 more in the pin evidence |
| 1 | V_BAT | D4.A, R11.1, R12.2, U1.32 (VBAT) |

## JP4 · Speaker pairs

Both SPKR pairs run directly to U1 with 3.3V and ground.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C1.A (+), C2.1, Q1.1 (G), Q2.1 (G), R1.2, R2.2, R3.2, R4.2, R6.2, R10.2, R13.2, U1.33 (VDD_PADS) and 1 more in the pin evidence |
| 5 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP3.11, JP5.1, JP6.2, U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 4 more in the pin evidence |
| 1 | SPKR_LN | U1.13 (SPKR_LN) |
| 2 | SPKR_LP | U1.14 (SPKR_LP) |
| 3 | SPKR_RN | U1.15 (SPKR_RN) |
| 4 | SPKR_RP | U1.16 (SPKR_RP) |

## JP5 · Mic pairs

Both MIC pairs, MIC_BIAS_A and ground reach U1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP3.11, JP4.5, JP6.2, U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 4 more in the pin evidence |
| 6 | MIC_BIAS_A | U1.17 (MIC_BIAS_A) |
| 3 | MIC_LN | U1.20 (MIC_LN) |
| 2 | MIC_LP | U1.21 (MIC_LP) |
| 5 | MIC_RN | U1.18 (MIC_RN) |
| 4 | MIC_RP | U1.19 (MIC_RP) |

## JP3 · Digital ports

RX/TX, CTS/RTS and USB_P/N reach U1. SPI and PCM share four pins under SPI/PCM control.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | CTS | R9.1, U1.40 (UART_CTS) |
| 11 | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP1.GND (6), JP4.5, JP5.1, JP6.2, U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 4 more in the pin evidence |
| 4 | PCM_CLK/CLK | U1.47 (PCM_CLK/CLK) |
| 2 | PCM_IN/MOSI | U1.49 (PCM_IN/MOSI) |
| 3 | PCM_OUT/MISO | U1.48 (PCM_OUT/MISO) |
| 5 | PCM_SYNC/CSB | U1.46 (PCM_SYNC/CSB) |
| 7 | RTS | Q2.2 (S), R6.1, U1.43 (UART_RTS) |
| 8 | RX | R8.1, U1.42 (UART_RX) |
| 6 | SPI_!PCM | R13.1, U1.45 (SPI_~{PCM}) |
| 9 | TX | Q1.2 (S), R1.1, U1.41 (UART_TX) |
| 13 | USB_N | U1.35 (USB_N) |
| 12 | USB_P | U1.36 (USB_P) |
| 15 | VREGEN | U1.28 (VREGEN) |
| 14 | V_USB | D6.A |
| 1 | !RESET | R10.1, U1.44 (~{RESET}) |

## JP2 · Module I/O

AIO_1, CAP_SENSE_1 to 4, LED outputs and PIO_0 to 7 reach U1.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AIO_1 | U1.12 (AIO_1) |
| 4 | CAP_SENSE_1 | U1.7 (CAP_SENSE_1) |
| 7 | CAP_SENSE_2 | U1.10 (CAP_SENSE_2) |
| 6 | CAP_SENSE_3 | U1.9 (CAP_SENSE_3) |
| 5 | CAP_SENSE_4 | U1.8 (CAP_SENSE_4) |
| 3 | LED_0 | D2.C, U1.37 (LED_0) |
| 2 | LED_1 | D3.C, U1.38 (LED_1) |
| 1 | LED_2 | D1.C, U1.39 (LED_2) |
| 11 | PIO_0 | U1.23 (PIO_0) |
| 12 | PIO_1 | U1.24 (PIO_1) |
| 16 | PIO_2 | U1.50 (PIO_2) |
| 15 | PIO_3 | U1.51 (PIO_3) |
| 14 | PIO_4 | U1.26 (PIO_4) |
| 13 | PIO_5 | U1.25 (PIO_5) |
| 9 | PIO_6 | U1.5 (PIO_6) |
| 10 | PIO_7 | U1.6 (PIO_7) |

## JP1 · FTDI serial

TX and RTS use Q1 and Q2. RX and CTS go through R8 and R9. V_FTDI feeds D5.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| CTS | 5V_CTS | R9.2 |
| DTR | 5V_RTS | Q2.3 (D), R7.1 |
| RXI | 5V_RX | R8.2 |
| TXO | 5V_TX | Q1.3 (D), R5.1 |
| GND | GND | C1.C (-), C2.2, C3.C (-), C4.2, JP3.11, JP4.5, JP5.1, JP6.2, U1.1 (GND), U1.11 (GND), U1.2 (GND), U1.22 (GND) and 4 more in the pin evidence |
| VCC | V_FTDI | D5.A |
