# Adafruit Prop Maker Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather sensor and lighting I/O

SCL and SDA accompany IRQ, SWITCH, NEOPIXEL and separate red, green and blue signals.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C4.1, IC4.1 (VDDIO), IC4.13 (ADC3), IC4.14 (VDD), IC4.15 (ADC2), IC4.16 (ADC1), IC4.8 (CS), JP4.15, R2.1, R3.1 |
| 5 | A0 | JP4.12, VR2.3 (E) |
| 6 | A1 | JP4.11 |
| 7 | A2 | JP4.10 |
| 8 | A3 | JP4.9 |
| 9 | A4 | JP4.8 |
| 10 | A5 | JP4.7 |
| 3 | AREF | JP4.14 |
| 25 | BLUE | JP1.4, Q4.1 (G), R4.1 |
| 27 | ENABLE | EN_PINS0.1, JP1.2 |
| 16 | G | JP4.1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C9.2, C15.2, EN_PINS0.2, IC2.1 (OE), IC2.3 (GND), IC4.10 (RES(GND)), IC4.12 (GND), IC4.5 (GND) and 16 more in the pin evidence |
| 24 | GREEN | JP1.5, Q5.1 (G), R5.1 |
| 20 | IRQ | IC4.11 (INT1), JP1.9 |
| 13 | MISO | JP4.4 |
| 12 | MOSI | JP4.5 |
| 19 | NEOPIXEL | IC2.2 (I), JP1.10 |
| 22 | POWER | JP1.7, Q2.1 (G), R11.1 |
| 23 | RED | JP1.6, Q6.1 (G), R6.1 |
| 1 | RESET | JP4.16, SW1.B (S), SW1.B' (S1) |
| 14 | RX | JP4.3 |
| 11 | SCK | JP4.6 |
| 18 | SCL | IC4.4 (SCL), JP1.11, R2.2 |
| 17 | SDA | IC4.6 (SDA), JP1.12, R3.2 |
| 21 | SWITCH | JP1.8, JP2.1 |
| 15 | TX | JP4.2 |
| 28 | VBAT | D2.A, JP1.1 |
| 26 | VBUS | D1.A, JP1.3 |

## JP1 · Prop controls

SCL/SDA and IRQ serve the accelerometer. RGB, NEOPIXEL and POWER reach switched branches.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | BLUE | MS1.25 (GPIO13), Q4.1 (G), R4.1 |
| 2 | ENABLE | EN_PINS0.1, MS1.27 (EN) |
| 5 | GREEN | MS1.24 (GPIO12), Q5.1 (G), R5.1 |
| 9 | IRQ | IC4.11 (INT1), MS1.20 (GPIO6) |
| 10 | NEOPIXEL | IC2.2 (I), MS1.19 (GPIO5) |
| 7 | POWER | MS1.22 (GPIO10), Q2.1 (G), R11.1 |
| 6 | RED | MS1.23 (GPIO11), Q6.1 (G), R6.1 |
| 11 | SCL | IC4.4 (SCL), MS1.18 (GPIOSCL), R2.2 |
| 12 | SDA | IC4.6 (SDA), MS1.17 (GPIOSDA), R3.2 |
| 8 | SWITCH | JP2.1, MS1.21 (GPIO9) |
| 1 | VBAT | D2.A, MS1.28 (VBAT) |
| 3 | VBUS | D1.A, MS1.26 (USB) |

## JP4 · Audio and host I/O

A0 feeds VR2. SPI and RX/TX contacts pass through from MS1.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | +3V3 | C4.1, IC4.1 (VDDIO), IC4.13 (ADC3), IC4.14 (VDD), IC4.15 (ADC2), IC4.16 (ADC1), IC4.8 (CS), MS1.2 (3V), R2.1, R3.1 |
| 12 | A0 | MS1.5 (GPIOA0), VR2.3 (E) |
| 11 | A1 | MS1.6 (GPIOA1) |
| 10 | A2 | MS1.7 (GPIOA2) |
| 9 | A3 | MS1.8 (GPIOA3) |
| 8 | A4 | MS1.9 (GPIOA4) |
| 7 | A5 | MS1.10 (GPIOA5) |
| 14 | AREF | MS1.3 (AREF) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C9.2, C15.2, EN_PINS0.2, IC2.1 (OE), IC2.3 (GND), IC4.10 (RES(GND)), IC4.12 (GND), IC4.5 (GND) and 16 more in the pin evidence |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 16 | RESET | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX) |

## EN_PINS0 · Control contacts

ENABLE and ground reach the power switch.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ENABLE | JP1.2, MS1.27 (EN) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C9.2, C15.2, IC2.1 (OE), IC2.3 (GND), IC4.10 (RES(GND)), IC4.12 (GND), IC4.5 (GND), IC4.7 (SDO) and 16 more in the pin evidence |

## JP2 · Switch contact

SWITCH and ground reach the host input.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C9.2, C15.2, EN_PINS0.2, IC2.1 (OE), IC2.3 (GND), IC4.10 (RES(GND)), IC4.12 (GND), IC4.5 (GND) and 16 more in the pin evidence |
| 1 | SWITCH | JP1.8, MS1.21 (GPIO9) |

## JP5 · RGB output

V+ and three switched resistor branches reach the four contacts.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(JP5-Pad2) | R7.2 |
| 3 | Net-(JP5-Pad3) | R8.2 |
| 4 | Net-(JP5-Pad4) | R9.2 |
| 1 | V+ | C1.1, C2.1, C3.1, C15.1, IC2.5 (VCC), NEO0.2, Q3.3 (D), U5.1 (/SD), U5.6 (VDD) |
