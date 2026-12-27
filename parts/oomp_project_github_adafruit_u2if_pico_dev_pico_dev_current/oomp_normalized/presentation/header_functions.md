# pico dev · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · Mode selection

MODE and GND are available for mode selection. No fitted link is assumed.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1, J16.2 and 20 more in the pin evidence |
| 2 | MODE | R1.2, U1.4 |

## J10 · SPI access

Access the synchronous serial bus · Exposes GND, +3V3, SPI0_MISO, SPI0_MOSI, SPI0_CK, SPI0_CS2 · connects to U1 Pico

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1, J16.2 and 20 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3, J4.3 and 9 more in the pin evidence |
| 4 | SPI0_MISO | J9.4, U1.21 |
| 3 | SPI0_MOSI | J9.3, U1.25 |
| 2 | SPI0_CK | J9.2, U1.24 |
| 5 | SPI0_CS2 | U1.26 |

## J11 · Pico I/O

GP21, GP22 and GP28 expose Pico I/O alongside +3V3 and GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J12.6, J15.1, J15.2, J15.3, J16.1, J16.2 and 20 more in the pin evidence |
| 5 | +3V3 | C2.1, C3.1, J10.1, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3, J4.3 and 9 more in the pin evidence |
| 2 | GP21 | U1.27 |
| 3 | GP22 | U1.29 |
| 4 | GP28 | U1.34 |

## J12 · SPI access

Access the synchronous serial bus · Exposes GND, +3V3, SPI1_CK_GP10, SPI1_MOSI_GP11, SPI1_MISO_GP12, SPI1_CS1_GP13 · connects to U1 Pico

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J15.1, J15.2, J15.3, J16.1, J16.2 and 20 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, J10.1, J11.5, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3, J4.3 and 9 more in the pin evidence |
| 2 | SPI1_CK_GP10 | U1.14 |
| 3 | SPI1_MOSI_GP11 | U1.15 |
| 4 | SPI1_MISO_GP12 | U1.16 |
| 5 | SPI1_CS1_GP13 | U1.17 |

## J13 · Power rails

Exposes +3V3

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J17.3, J17.2, J17.1, J3.3, J4.3, J5.4, J6.4 and 7 more in the pin evidence |
| 2 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J17.3, J17.2, J17.1, J3.3, J4.3, J5.4, J6.4 and 7 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J17.3, J17.2, J17.1, J3.3, J4.3, J5.4, J6.4 and 7 more in the pin evidence |

## J14 · Power rails

Exposes +5V

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, D1.1, U1.39 |
| 2 | +5V | C1.1, D1.1, U1.39 |
| 3 | +5V | C1.1, D1.1, U1.39 |

## J15 · Ground access

Connect the common return · Exposes GND

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J16.1, J16.2, J16.3, J18.1 and 18 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J16.1, J16.2, J16.3, J18.1 and 18 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J16.1, J16.2, J16.3, J18.1 and 18 more in the pin evidence |

## J16 · Ground access

Connect the common return · Exposes GND

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J18.1 and 18 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J18.1 and 18 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J18.1 and 18 more in the pin evidence |

## J17 · Power rails

Exposes +3V3

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J3.3, J4.3, J5.4, J6.4 and 7 more in the pin evidence |
| 2 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J3.3, J4.3, J5.4, J6.4 and 7 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J3.3, J4.3, J5.4, J6.4 and 7 more in the pin evidence |

## J18 · Pico I/O

GP6 and GP7 expose Pico I/O alongside GND.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 2 | GP7 | U1.10 |
| 3 | GP6 | U1.9 |

## J2 · SWD debug

Connect a debugger to clock and data · Exposes GND, +5VD, SWCLK, SWDIO · connects to U1 Pico

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 1 | +5VD | D1.2 |
| 2 | SWCLK | U1.41 |
| 3 | SWDIO | U1.43 |

## J3 · Analog signals

Measure or supply an analog signal · Exposes +3V3, ADC0, AGND · connects to U1 Pico

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J4.3 and 9 more in the pin evidence |
| 2 | ADC0 | U1.31 |
| 1 | AGND | J4.1, U1.33 |

## J4 · Analog signals

Measure or supply an analog signal · Exposes +3V3, AGND, ADC1 · connects to U1 Pico

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3 and 9 more in the pin evidence |
| 1 | AGND | J3.1, U1.33 |
| 2 | ADC1 | U1.32 |

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SCL_0, SDA_0 · connects to U1 Pico

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3 and 9 more in the pin evidence |
| 2 | SCL_0 | J6.2, J7.2, U1.7 |
| 3 | SDA_0 | J6.3, J7.3, U1.6 |

## J6 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SCL_0, SDA_0 · connects to U1 Pico

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3 and 9 more in the pin evidence |
| 2 | SCL_0 | J5.2, J7.2, U1.7 |
| 3 | SDA_0 | J5.3, J7.3, U1.6 |

## J7 · I²C access

Connect a controller to the clock and data pair · Exposes GND, +3V3, SCL_0, SDA_0 · connects to U1 Pico

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 4 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3 and 9 more in the pin evidence |
| 2 | SCL_0 | J5.2, J6.2, U1.7 |
| 3 | SDA_0 | J5.3, J6.3, U1.6 |

## J8 · UART serial

Connect serial transmit and receive lines · Exposes GND, U_RX, U_TX · connects to U1 Pico

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 2 | U_RX | U1.2 |
| 3 | U_TX | U1.1 |

## J9 · SPI access

Access the synchronous serial bus · Exposes GND, +3V3, SPI0_CS1, SPI0_MISO, SPI0_MOSI, SPI0_CK · connects to U1 Pico

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.2, D2.1, J1.1, J10.6, J11.1, J12.6, J15.1, J15.2, J15.3, J16.1 and 20 more in the pin evidence |
| 1 | +3V3 | C2.1, C3.1, J10.1, J11.5, J12.1, J13.3, J13.2, J13.1, J17.3, J17.2, J17.1, J3.3 and 9 more in the pin evidence |
| 5 | SPI0_CS1 | U1.22 |
| 4 | SPI0_MISO | J10.4, U1.21 |
| 3 | SPI0_MOSI | J10.3, U1.25 |
| 2 | SPI0_CK | J10.2, U1.24 |
