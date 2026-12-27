# Adafruit Voice Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI1 · Pi audio host

I2S clock, frame and both data lines reach IC3. SCL and SDA share CONN3. PWM0 reaches NEOPIX0 via R7. Paired lands repeat access.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), R1.2, SJ1.3 |
| 17 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), R1.2, SJ1.3 |
| S1 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), R1.2, SJ1.3 |
| S17 | 3.3V | C12.1, IC3.10 (DBVDD), IC3.8 (DCVDD), OSC1.4 (VCC), SW6.S1, SW6.S2, CONN3.2 (V+), R1.2, SJ1.3 |
| 2 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), C9.1, C10.1, C11.1, LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, U3.1 (IN) and 1 more in the pin evidence |
| 4 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), C9.1, C10.1, C11.1, LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, U3.1 (IN) and 1 more in the pin evidence |
| S2 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), C9.1, C10.1, C11.1, LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, U3.1 (IN) and 1 more in the pin evidence |
| S4 | 5.0V | C32.1, C33.1, IC3.21 (SPKVDD2), IC3.26 (SPKVDD1), C9.1, C10.1, C11.1, LED1.4 (VDD), LED2.4 (VDD), LED3.4 (VDD), SJ1.1, U3.1 (IN) and 1 more in the pin evidence |
| 11 | BUTTON | R1.1, SW1.B (S), SW1.B' (S1) |
| S11 | BUTTON | R1.1, SW1.B (S), SW1.B' (S1) |
| 14 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S14 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S20 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S25 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S30 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S34 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S39 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S6 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| S9 | GND | C1.2, C2.2, C7.2, C8.2, C12.2, C16.2, C18.2, C19.2, C20.2, C21.2, C22.2, C25.2 and 37 more in the pin evidence |
| 12 | I2S_BCLK | IC3.12 (BCLK) |
| S12 | I2S_BCLK | IC3.12 (BCLK) |
| 38 | I2S_DIN | IC3.16 (ADCDAT) |
| S38 | I2S_DIN | IC3.16 (ADCDAT) |
| 40 | I2S_DOUT | IC3.14 (DACDAT) |
| S40 | I2S_DOUT | IC3.14 (DACDAT) |
| 35 | I2S_LRCLK | IC3.13 (DACLRC), IC3.15 (ADCLRC/GPIO1) |
| S35 | I2S_LRCLK | IC3.13 (DACLRC), IC3.15 (ADCLRC/GPIO1) |
| 31 | LEDC | LED1.2 (CKI) |
| S31 | LEDC | LED1.2 (CKI) |
| 29 | LEDD | LED1.1 (DI) |
| S29 | LEDD | LED1.1 (DI) |
| 24 | Net-(RPI1-#SPI_CE0-Pad24) | — |
| S24 | Net-(RPI1-#SPI_CE0-Pad24) | — |
| 26 | Net-(RPI1-#SPI_CE1-Pad26) | — |
| S26 | Net-(RPI1-#SPI_CE1-Pad26) | — |
| 28 | Net-(RPI1-EECLK-Pad28) | — |
| S28 | Net-(RPI1-EECLK-Pad28) | — |
| 27 | Net-(RPI1-EEDATA-Pad27) | — |
| S27 | Net-(RPI1-EEDATA-Pad27) | — |
| 7 | Net-(RPI1-GPIO4-Pad7) | — |
| S7 | Net-(RPI1-GPIO4-Pad7) | — |
| 33 | Net-(RPI1-GPIO13-Pad33) | — |
| S33 | Net-(RPI1-GPIO13-Pad33) | — |
| 36 | Net-(RPI1-GPIO16-Pad36) | — |
| S36 | Net-(RPI1-GPIO16-Pad36) | — |
| 15 | Net-(RPI1-GPIO22-Pad15) | — |
| S15 | Net-(RPI1-GPIO22-Pad15) | — |
| 16 | Net-(RPI1-GPIO23-Pad16) | — |
| S16 | Net-(RPI1-GPIO23-Pad16) | — |
| 18 | Net-(RPI1-GPIO24-Pad18) | — |
| S18 | Net-(RPI1-GPIO24-Pad18) | — |
| 22 | Net-(RPI1-GPIO25-Pad22) | — |
| S22 | Net-(RPI1-GPIO25-Pad22) | — |
| 37 | Net-(RPI1-GPIO26-Pad37) | — |
| S37 | Net-(RPI1-GPIO26-Pad37) | — |
| 13 | Net-(RPI1-GPIO27-Pad13) | — |
| S13 | Net-(RPI1-GPIO27-Pad13) | — |
| 10 | Net-(RPI1-RXD-Pad10) | — |
| S10 | Net-(RPI1-RXD-Pad10) | — |
| 21 | Net-(RPI1-SPI_MISO-Pad21) | — |
| S21 | Net-(RPI1-SPI_MISO-Pad21) | — |
| 19 | Net-(RPI1-SPI_MOSI-Pad19) | — |
| S19 | Net-(RPI1-SPI_MOSI-Pad19) | — |
| 23 | Net-(RPI1-SPI_SCLK-Pad23) | — |
| S23 | Net-(RPI1-SPI_SCLK-Pad23) | — |
| 8 | Net-(RPI1-TXD-Pad8) | — |
| S8 | Net-(RPI1-TXD-Pad8) | — |
| 32 | PWM0 | D1.C, R7.2 |
| S32 | PWM0 | D1.C, R7.2 |
| 5 | SCL | IC3.17 (SCL), CONN3.4 (SCL) |
| S5 | SCL | IC3.17 (SCL), CONN3.4 (SCL) |
| 3 | SDA | IC3.18 (SDA), CONN3.3 (SDA) |
| S3 | SDA | IC3.18 (SDA), CONN3.3 (SDA) |
