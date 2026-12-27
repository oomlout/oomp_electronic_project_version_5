# Adafruit Brain Craft HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm IC4 reset supervisor. APX803-SAG value differs from AXP083-SAG device.

## CONN1 · Pi signal access

RXD, TXD, I2S, I2C and TFT SPI repeat RPI1 alongside joystick, button, LED, PWM and fan controls. Use JP4 or JP5 for ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | BUTTON | R9.3 (1), SW1.B (S), SW1.B' (S1), RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 5 | FAN | Q1.1 (G), R3.1, RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 7 | I2S_BCLK | IC3.12 (BCLK), RPI1.12 (GPIO18), RPI1.S12 (GPIO18) |
| 24 | I2S_DIN | IC3.16 (ADCDAT), RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |
| 25 | I2S_DOUT | IC3.14 (DACDAT), RPI1.40 (GPIO21), RPI1.S40 (GPIO21) |
| 23 | I2S_LRCLK | IC3.13 (DACLRC), IC3.15 (ADCLRC/GPIO1), RPI1.35 (GPIO19), RPI1.S35 (GPIO19) |
| 8 | JOY_D | R10.1, SW5.3 (S), RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 22 | JOY_IN | R9.4 (1), SW5.6 (IN), RPI1.36 (GPIO16), RPI1.S36 (GPIO16) |
| 9 | JOY_L | R10.2 (1), SW5.2 (W), RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 11 | JOY_R | R9.2 (1), SW5.5 (E), RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 10 | JOY_U | R9.1, SW5.1 (N), RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 19 | LEDC | LED1.2 (CKI), RPI1.31 (GPIO6), RPI1.S31 (GPIO6) |
| 18 | LEDD | LED1.1 (DI), RPI1.29 (GPIO5), RPI1.S29 (GPIO5) |
| 20 | PWM0 | D1.C, R7.2, RPI1.32 (GPIO12), RPI1.S32 (GPIO12) |
| 21 | PWM1 | D2.C, R8.2, RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | IC3.17 (SCL), CONN3.4 (SCL), RPI1.5 (SCL), RPI1.S5 (SCL) |
| 1 | SDA | IC3.18 (SDA), CONN3.3 (SDA), RPI1.3 (SDA), RPI1.S3 (SDA) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 16 | TFT_CS | TFT2.18 (~{CS}), RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 12 | TFT_DC | TFT2.16 (~{WR}/D~{C}), RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 13 | TFT_MOSI | TFT2.21 (SDA), RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 15 | TFT_SCLK | TFT2.17 (RS/CLK), RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP4 · Pi rails

3.3V, 5.0V and ground parallel the Pi header.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), IC4.3 (VCC), R1.2, R2.2, R9.5 (2), R9.6 (2) and 14 more in the pin evidence |
| 3 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, C9.1, C10.1, C11.1, D3.C and 8 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 81 more in the pin evidence |

## JP5 · Pi rails

3.3V, 5.0V and ground parallel the Pi header.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), IC4.3 (VCC), R1.2, R2.2, R9.5 (2), R9.6 (2) and 14 more in the pin evidence |
| 3 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, C9.1, C10.1, C11.1, D3.C and 8 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 81 more in the pin evidence |

## RPI1 · Pi audio and display

I2S and I2C reach IC3. SPI drives TFT2. FAN reaches Q1 and UART repeats at CONN1. Check PWM0 and PWM1 loading.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), IC4.3 (VCC), R1.2, R2.2, R9.5 (2), R9.6 (2) and 11 more in the pin evidence |
| 17 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), IC4.3 (VCC), R1.2, R2.2, R9.5 (2), R9.6 (2) and 11 more in the pin evidence |
| S1 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), IC4.3 (VCC), R1.2, R2.2, R9.5 (2), R9.6 (2) and 11 more in the pin evidence |
| S17 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), IC4.3 (VCC), R1.2, R2.2, R9.5 (2), R9.6 (2) and 11 more in the pin evidence |
| 2 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, C9.1, C10.1, C11.1, D3.C and 5 more in the pin evidence |
| 4 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, C9.1, C10.1, C11.1, D3.C and 5 more in the pin evidence |
| S2 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, C9.1, C10.1, C11.1, D3.C and 5 more in the pin evidence |
| S4 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, C9.1, C10.1, C11.1, D3.C and 5 more in the pin evidence |
| 11 | BUTTON | R9.3 (1), SW1.B (S), SW1.B' (S1), CONN1.6 |
| S11 | BUTTON | R9.3 (1), SW1.B (S), SW1.B' (S1), CONN1.6 |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 7 | FAN | CONN1.5, Q1.1 (G), R3.1 |
| S7 | FAN | CONN1.5, Q1.1 (G), R3.1 |
| 14 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S14 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S20 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S25 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S30 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S34 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S39 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S6 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| S9 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C15.2, C16.2, C17.2, C18.2, C19.2, C20.2, C21.2 and 66 more in the pin evidence |
| 12 | I2S_BCLK | IC3.12 (BCLK), CONN1.7 |
| S12 | I2S_BCLK | IC3.12 (BCLK), CONN1.7 |
| 38 | I2S_DIN | IC3.16 (ADCDAT), CONN1.24 |
| S38 | I2S_DIN | IC3.16 (ADCDAT), CONN1.24 |
| 40 | I2S_DOUT | IC3.14 (DACDAT), CONN1.25 |
| S40 | I2S_DOUT | IC3.14 (DACDAT), CONN1.25 |
| 35 | I2S_LRCLK | IC3.13 (DACLRC), IC3.15 (ADCLRC/GPIO1), CONN1.23 |
| S35 | I2S_LRCLK | IC3.13 (DACLRC), IC3.15 (ADCLRC/GPIO1), CONN1.23 |
| 13 | JOY_D | R10.1, SW5.3 (S), CONN1.8 |
| S13 | JOY_D | R10.1, SW5.3 (S), CONN1.8 |
| 36 | JOY_IN | R9.4 (1), SW5.6 (IN), CONN1.22 |
| S36 | JOY_IN | R9.4 (1), SW5.6 (IN), CONN1.22 |
| 15 | JOY_L | R10.2 (1), SW5.2 (W), CONN1.9 |
| S15 | JOY_L | R10.2 (1), SW5.2 (W), CONN1.9 |
| 18 | JOY_R | R9.2 (1), SW5.5 (E), CONN1.11 |
| S18 | JOY_R | R9.2 (1), SW5.5 (E), CONN1.11 |
| 16 | JOY_U | R9.1, SW5.1 (N), CONN1.10 |
| S16 | JOY_U | R9.1, SW5.1 (N), CONN1.10 |
| 31 | LEDC | LED1.2 (CKI), CONN1.19 |
| S31 | LEDC | LED1.2 (CKI), CONN1.19 |
| 29 | LEDD | LED1.1 (DI), CONN1.18 |
| S29 | LEDD | LED1.1 (DI), CONN1.18 |
| 37 | LITE | Q3.1 (G), R2.1 |
| S37 | LITE | Q3.1 (G), R2.1 |
| 32 | PWM0 | D1.C, R7.2, CONN1.20 |
| S32 | PWM0 | D1.C, R7.2, CONN1.20 |
| 33 | PWM1 | D2.C, R8.2, CONN1.21 |
| S33 | PWM1 | D2.C, R8.2, CONN1.21 |
| 10 | RXD | CONN1.4 |
| S10 | RXD | CONN1.4 |
| 5 | SCL | IC3.17 (SCL), CONN3.4 (SCL), CONN1.2 |
| S5 | SCL | IC3.17 (SCL), CONN3.4 (SCL), CONN1.2 |
| 3 | SDA | IC3.18 (SDA), CONN3.3 (SDA), CONN1.1 |
| S3 | SDA | IC3.18 (SDA), CONN3.3 (SDA), CONN1.1 |
| 26 | SPI_CE1 | CONN1.17 |
| S26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| S21 | SPI_MISO | CONN1.14 |
| 24 | TFT_CS | TFT2.18 (~{CS}), CONN1.16 |
| S24 | TFT_CS | TFT2.18 (~{CS}), CONN1.16 |
| 22 | TFT_DC | TFT2.16 (~{WR}/D~{C}), CONN1.12 |
| S22 | TFT_DC | TFT2.16 (~{WR}/D~{C}), CONN1.12 |
| 19 | TFT_MOSI | TFT2.21 (SDA), CONN1.13 |
| S19 | TFT_MOSI | TFT2.21 (SDA), CONN1.13 |
| 23 | TFT_SCLK | TFT2.17 (RS/CLK), CONN1.15 |
| S23 | TFT_SCLK | TFT2.17 (RS/CLK), CONN1.15 |
| 8 | TXD | CONN1.3 |
| S8 | TXD | CONN1.3 |
