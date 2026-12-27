# pico dev · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · Mode selection

MODE and GND are available for mode selection. No fitted link is assumed.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J10.1, J12.1, J15.1, J15.2, J15.3, J16.1 and 27 more in the pin evidence |
| 2 | MODE | R1.2, U1.34 |

## J10 · SPI access

Access the synchronous serial bus · Exposes GND, +3V3, SPI0_CS2, SPI0_MISO, SPI0_CK, SPI0_MOSI · connects to U1 Pico

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J12.1, J15.1, J15.2, J15.3, J16.1 and 27 more in the pin evidence |
| 6 | +3V3 | C2.1, C3.1, C4.1, C5.1, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J19.5 and 14 more in the pin evidence |
| 2 | SPI0_CS2 | U1.26 |
| 3 | SPI0_MISO | J9.3, U1.21 |
| 4 | SPI0_CK | J9.4, U1.24 |
| 5 | SPI0_MOSI | J9.5, U1.25 |

## J12 · SPI, I²S and GPIO

GP10 through GP12 share the SPI1 clock and data lines with I²S clock, word select and data. GP13 carries SPI chip select.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J15.1, J15.2, J15.3, J16.1 and 27 more in the pin evidence |
| 6 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J19.5 and 14 more in the pin evidence |
| 2 | SPI1_CS1_GP13 | U1.17 |
| 5 | SPI1_CK_GP10_I2S_CLK | J19.4, U1.14 |
| 4 | SPI1_MOSI_GP11_I2S_WS | J19.3, U1.15 |
| 3 | SPI1_MISO_GP12_I2S_SD | J19.2, U1.16 |

## J13 · Power rails

Exposes +3V3

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J17.3, J17.2, J17.1, J19.5, J22.4, J23.4 and 12 more in the pin evidence |
| 2 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J17.3, J17.2, J17.1, J19.5, J22.4, J23.4 and 12 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J17.3, J17.2, J17.1, J19.5, J22.4, J23.4 and 12 more in the pin evidence |

## J14 · Power rails

Exposes +5V

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, D1.1, R6.1, U1.39 |
| 2 | +5V | C1.1, D1.1, R6.1, U1.39 |
| 3 | +5V | C1.1, D1.1, R6.1, U1.39 |

## J15 · Ground access

Connect the common return · Exposes GND

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J16.1, J16.2, J16.3 and 25 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J16.1, J16.2, J16.3 and 25 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J16.1, J16.2, J16.3 and 25 more in the pin evidence |

## J16 · Ground access

Connect the common return · Exposes GND

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 25 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 25 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 25 more in the pin evidence |

## J17 · Power rails

Exposes +3V3

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J19.5, J22.4, J23.4 and 12 more in the pin evidence |
| 2 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J19.5, J22.4, J23.4 and 12 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J19.5, J22.4, J23.4 and 12 more in the pin evidence |

## J18 · Pico I/O and buttons

GP6 through GP9 expose Pico I/O. GP8 and GP9 also reach SW3 and SW2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 2 | GP9 | R2.2, SW2.1, U1.12 |
| 3 | GP8 | R3.2, SW3.1, U1.11 |
| 4 | GP7 | U1.10 |
| 5 | GP6 | U1.9 |

## J19 · I²S audio on shared SPI pins

I2S_CLK, I2S_WS and I2S_SD share GP10 through GP12 with SPI1 on J12.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 5 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 4 | SPI1_CK_GP10_I2S_CLK | J12.5, U1.14 |
| 3 | SPI1_MOSI_GP11_I2S_WS | J12.4, U1.15 |
| 2 | SPI1_MISO_GP12_I2S_SD | J12.3, U1.16 |

## J2 · SWD debug

Connect a debugger to clock and data · Exposes GND, +5VD, SWCLK, SWDIO · connects to U1 Pico

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 4 | +5VD | D1.2 |
| 3 | SWCLK | U1.41 |
| 2 | SWDIO | U1.43 |

## J20 · Pico I/O

GP2 and GP3 expose Pico I/O alongside GND.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 3 | GP2 | U1.4 |
| 2 | GP3 | U1.5 |

## J21 · RGB LED data

WS2812_3V and WS2812B_5V expose opposite sides of Q1 alongside GND.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 26 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 26 more in the pin evidence |
| 1 | WS2812_3V | Q1.2, R5.2, U1.27 |
| 4 | WS2812B_5V | Q1.3, R6.2 |

## J22 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SDA1_GP14, SCL1_GP15 · connects to U1 Pico / U2 SSD1306_I2C

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | SDA1_GP14 | J23.2, U1.19, U2.4 |
| 3 | SCL1_GP15 | J23.3, U1.20, U2.3 |

## J23 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SDA1_GP14, SCL1_GP15 · connects to U1 Pico / U2 SSD1306_I2C

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | SDA1_GP14 | J22.2, U1.19, U2.4 |
| 3 | SCL1_GP15 | J22.3, U1.20, U2.3 |

## J3 · Analog signals

Measure or supply an analog signal · Exposes +3V3, ADC0, AGND, ADC1 · connects to U1 Pico

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 3 | ADC0 | U1.31 |
| 1 | AGND | U1.33 |
| 2 | ADC1 | U1.32 |

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SCL_0, SDA_0 · connects to U1 Pico

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | SCL_0 | J6.2, J7.2, U1.7 |
| 3 | SDA_0 | J6.3, J7.3, U1.6 |

## J6 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SCL_0, SDA_0 · connects to U1 Pico

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | SCL_0 | J5.2, J7.2, U1.7 |
| 3 | SDA_0 | J5.3, J7.3, U1.6 |

## J7 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SCL_0, SDA_0 · connects to U1 Pico

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | SCL_0 | J5.2, J6.2, U1.7 |
| 3 | SDA_0 | J5.3, J6.3, U1.6 |

## J8 · UART serial

Connect serial transmit and receive lines · Exposes GND, U_RX, U_TX · connects to U1 Pico

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 2 | U_RX | U1.2 |
| 3 | U_TX | U1.1 |

## J9 · SPI access

Access the synchronous serial bus · Exposes GND, +3V3, SPI0_CS1, SPI0_MISO, SPI0_CK, SPI0_MOSI · connects to U1 Pico

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.1, J1.1, J10.1, J12.1, J15.1, J15.2, J15.3 and 27 more in the pin evidence |
| 6 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | SPI0_CS1 | U1.22 |
| 3 | SPI0_MISO | J10.3, U1.21 |
| 4 | SPI0_CK | J10.4, U1.24 |
| 5 | SPI0_MOSI | J10.5, U1.25 |

## JP1 · LCD power contacts

LCD_POWER exposes +3V3 and a separate contact to U2. Check the jumper before assuming a connection.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | C2.1, C3.1, C4.1, C5.1, J10.6, J12.6, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1 and 14 more in the pin evidence |
| 2 | Net-(JP1-Pad2) | U2.2 |
