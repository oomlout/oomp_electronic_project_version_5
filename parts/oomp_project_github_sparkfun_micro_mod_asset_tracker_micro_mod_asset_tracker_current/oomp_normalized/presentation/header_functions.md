# Micro Mod Asset Tracker · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J12 · Host I2C

I2C_SCL and I2C_SDA share J4 and J7. Check pull-ups before attaching a device.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C14.1, C15.1, C16.1, C24.1, C31.1, C54.1, D3.2 (A1), EN0.2, IC3.15 (VCCB), J2.1 (VCC), J4.2 (3.3V), J4.74 (3.3V) and 30 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 166 more in the pin evidence |
| 4 | I2C_SCL | J4.14 (I2C_SCL), J7.4, R12.1, U4.7 (SCL) |
| 3 | I2C_SDA | J4.12 (I2C_SDA), J7.3, R7.1, U4.8 (SDA) |

## J9 · Reset tap

Reset reaches J4 and the SWD row.

[Highlight B114](functional_blocks.html#B114) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !RESET! | C9.1, J2.10 (~{RESET}), J4.6 (~{RESET}), R15.1, S1.3 (2), S1.4 (2), U8.2 (A) |

## J16 · Battery access

V_BATT and GND join J15 and the charge circuit.

[Highlight B115](functional_blocks.html#B115) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 166 more in the pin evidence |
| 1 | V_BATT | C6.1, D7.A, J15.2 (+), U2.3 (VBAT), U4.2 (CELL), U4.3 (VDD) |

## J10 · Return row

All six contacts join the processor ground.

[Highlight B116](functional_blocks.html#B116) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 161 more in the pin evidence |
| 2 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 161 more in the pin evidence |
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 161 more in the pin evidence |
| 4 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 161 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 161 more in the pin evidence |
| 6 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 161 more in the pin evidence |

## J8 · Processor breakout

A0, A1, D0, D1, PWM0 and PWM1 reach J4. D0 also appears on J5.

[Highlight B117](functional_blocks.html#B117) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | J4.34 (A0) |
| 2 | A1 | J4.38 (A1) |
| 5 | D0 | J4.10 (D0), J5.4 |
| 6 | D1 | J4.18 (D1/CAM_TRIG) |
| 3 | PWM0 | J4.32 (PWM0) |
| 4 | PWM1 | J4.47 (PWM1) |

## J6 · Logic rails

1.8V, 3.3V, VCCIO and VIN are distinct contacts. Verify translation at IC1 to IC3.

[Highlight B118](functional_blocks.html#B118) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 1.8V | C52.1, C53.1, IC3.1 (DIR1), IC3.16 (VCCA), Q10.1 (G), R48.2, U13.13 (VDD), U13.8 (VDDIO), U14.5 (OUT) |
| 2 | 3.3V | C14.1, C15.1, C16.1, C24.1, C31.1, C54.1, D3.2 (A1), EN0.2, IC3.15 (VCCB), J2.1 (VCC), J4.2 (3.3V), J4.74 (3.3V) and 30 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 166 more in the pin evidence |
| 3 | VCCIO | R31.1, C22.1, C23.1, DSR0.3, IC1.1 (DIR1), IC1.16 (VCCA), IC1.7 (DIR3), IC2.16 (VCCA), IC2.2 (DIR2), IC2.7 (DIR3), Q5.1 (G), R29.2 and 2 more in the pin evidence |
| 1 | VIN | BYP0.2, C1.1, C2.+, C13.1, D5.A, D7.C, F2.2, J4.9 (USB_VIN), R5.2, U2.4 (VIN), U5.8 (IN), VIN/3.2 and 2 more in the pin evidence |

## J14 · Modem I2C

SARA_SCL and SARA_SDA reach U7 before the modem 1.8V side. Check VCCIO.

[Highlight B119](functional_blocks.html#B119) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C14.1, C15.1, C16.1, C24.1, C31.1, C54.1, D3.2 (A1), EN0.2, IC3.15 (VCCB), J2.1 (VCC), J4.2 (3.3V), J4.74 (3.3V) and 30 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 166 more in the pin evidence |
| 4 | SARA_SCL | JP7.1, R4.1, U7.P6 (SCL2) |
| 3 | SARA_SDA | JP8.1, R1.1, U7.P5 (SDA2) |

## J19 · Drain access

Net-(Q3-D) to Q3.

[Highlight B120](functional_blocks.html#B120) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$36 | Q3.3 (D), R35.1, R39.1 |

## J5 · Shared SPI

SCK, SDI and SDO join J4 and J11. D0 and ground accompany the bus. Check card selection.

[Highlight B121](functional_blocks.html#B121) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D0 | J4.10 (D0), J8.5 |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 166 more in the pin evidence |
| 1 | SPI_SCK | IC3.12 (B3), J4.57 (SPI_SCK), J11.SCLK (CLK/SCK) |
| 3 | SPI_SDI | J4.61 (SPI_SDI), J11.DO/DAT0 (DAT0/SDO), Q10.3 (D), R22.1 |
| 2 | SPI_SDO | IC3.13 (B2), J4.59 (SPI_SDO), J11.DI/CMD (CMD/SDI) |

## J13 · Drain access

Net-(Q1-D) to Q1.

[Highlight B122](functional_blocks.html#B122) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$33 | Q1.3 (D), R33.1, R38.1 |

## J2 · SWD debug

SWDCK and SWDIO reach the processor socket J4 alongside reset, 3.3V and ground.

[Highlight B123](functional_blocks.html#B123) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C14.1, C15.1, C16.1, C24.1, C31.1, C54.1, D3.2 (A1), EN0.2, IC3.15 (VCCB), J4.2 (3.3V), J4.74 (3.3V), J6.2 and 30 more in the pin evidence |
| 3 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 164 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 164 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 164 more in the pin evidence |
| 4 | SWDCK | J4.21 (SWDCK) |
| 2 | SWDIO | J4.23 (SWDIO) |
| 6 | unconnected-(J2-SWO-Pad6) | — |
| 10 | !RESET! | C9.1, J4.6 (~{RESET}), J9.1, R15.1, S1.3 (2), S1.4 (2), U8.2 (A) |

## J18 · Modem USB

SARA_USB_D+ and SARA_USB_D- reach U1 with VUSB_DET and ground. Verify detect bias.

[Highlight B124](functional_blocks.html#B124) · Physical role `connector/header/usb`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | BT1.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1 and 166 more in the pin evidence |
| 2 | SARA_USB_D+ | JP4.2, U1.29 (USB_D+) |
| 1 | SARA_USB_D- | JP3.2, U1.28 (USB_D-) |
| 3 | SARA_VUSB_DET | JP5.2, U1.17 (VUSB_DET) |
