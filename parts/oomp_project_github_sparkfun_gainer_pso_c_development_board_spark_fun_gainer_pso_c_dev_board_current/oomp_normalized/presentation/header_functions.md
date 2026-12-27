# Spark Fun Gainer PSo C Dev Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Analog signals

Measure or supply an analog signal · Exposes AIN1, AIN2, AIN3, AIN4 · connects to U1 CY8C29466-24SOIC

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AIN1 | U1.1 (P0_7) |
| 2 | AIN2 | U1.2 (P0_5) |
| 3 | AIN3 | U1.3 (P0_3) |
| 4 | AIN4 | U1.4 (P0_1) |

## JP7 · Analog signals

Measure or supply an analog signal · Exposes AOUT1, AOUT2, AOUT3, AOUT4 · connects to U1 CY8C29466-24SOIC

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AOUT1 | U1.5 (P2_7) |
| 2 | AOUT2 | U1.6 (P2_5) |
| 3 | AOUT3 | U1.7 (P2_3) |
| 4 | AOUT4 | U1.8 (P2_1) |

## JP6 · Digital inputs

DIN1 through DIN4 reach four independent PSoC pins.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIN1 | U1.27 (P0_6) |
| 2 | DIN2 | U1.26 (P0_4) |
| 3 | DIN3 | U1.25 (P0_2) |
| 4 | DIN4 | U1.24 (P0_0) |

## JP8 · Digital outputs

DOUT1 through DOUT4 reach four independent PSoC pins.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DOUT1 | U1.20 (P2_0) |
| 2 | DOUT2 | U1.18 (P1_6) |
| 3 | DOUT3 | U1.17 (P1_4) |
| 4 | DOUT4 | U1.16 (P1_2) |

## JP9 · I2C and reset

I2CSCL and I2CSDA accompany XRES, 5V and ground.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.1, C2.1, C3.A (+), F1.2, JP1.1, JP3.1, R1.2, R3.2, R4.2, S1.3, S1.4, U1.28 (VDD) and 2 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.C (-), C5.2, JP1.2, JP1.3, JP2.1, JP2.2, JP3.2, JP3.3, LED1.C, LED2.C and 7 more in the pin evidence |
| 4 | I2CSCL | U1.13 (P1_1) |
| 5 | I2CSDA | U1.15 (P1_0) |
| 3 | XRES | U1.19 (XRES) |

## JP2 · Ground access

Connect the common return · Exposes GND

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.C (-), C5.2, JP1.2, JP1.3, JP3.2, JP3.3, JP9.2, LED1.C, LED2.C, U1.14 (VSS) and 6 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.C (-), C5.2, JP1.2, JP1.3, JP3.2, JP3.3, JP9.2, LED1.C, LED2.C, U1.14 (VSS) and 6 more in the pin evidence |

## JP1 · Power rails

Exposes 3.3V, 5V, GND

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C5.1, JP3.4, U2.17 (3V3OUT) |
| 1 | 5V | C1.1, C2.1, C3.A (+), F1.2, JP3.1, JP9.1, R1.2, R3.2, R4.2, S1.3, S1.4, U1.28 (VDD) and 2 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.C (-), C5.2, JP2.1, JP2.2, JP3.2, JP3.3, JP9.2, LED1.C, LED2.C, U1.14 (VSS) and 6 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.C (-), C5.2, JP2.1, JP2.2, JP3.2, JP3.3, JP9.2, LED1.C, LED2.C, U1.14 (VSS) and 6 more in the pin evidence |

## JP3 · Power rails

Exposes 3.3V, 5V, GND

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C5.1, JP1.4, U2.17 (3V3OUT) |
| 1 | 5V | C1.1, C2.1, C3.A (+), F1.2, JP1.1, JP9.1, R1.2, R3.2, R4.2, S1.3, S1.4, U1.28 (VDD) and 2 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.C (-), C5.2, JP1.2, JP1.3, JP2.1, JP2.2, JP9.2, LED1.C, LED2.C, U1.14 (VSS) and 6 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.C (-), C5.2, JP1.2, JP1.3, JP2.1, JP2.2, JP9.2, LED1.C, LED2.C, U1.14 (VSS) and 6 more in the pin evidence |

## JP4 · UART serial

Connect serial transmit and receive lines · Exposes RX, TX · connects to U1 CY8C29466-24SOIC

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RX | R5.2, U1.21 (P2_2) |
| 1 | TX | R6.2, U1.23 (P2_6) |
