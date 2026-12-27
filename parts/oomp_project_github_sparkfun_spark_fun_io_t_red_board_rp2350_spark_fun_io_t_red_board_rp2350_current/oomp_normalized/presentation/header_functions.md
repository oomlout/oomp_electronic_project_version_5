# SparkFun IoT RedBoard - RP2350 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · Shared buses

IO4/5 share the I2C pair with J13 and J11. IO20 to IO23 carry SPI with IO34 and IO35 alongside.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | /IO4_SDA | H1.D18 (D18/SDA), J11.2 (Pin_2), J13.3 (Pin_3), R6.1, U1.1 (GPIO4), U8.8 (SDA) |
| 1 | /IO5_SCL | H1.D19 (D19/SCL), J11.3 (Pin_3), J13.4 (Pin_4), R5.1, U1.2 (GPIO5), U8.7 (SCL) |
| 6 | /IO20_POCI | H1.D12 (D12/POCI), U1.20 (GPIO20) |
| 8 | /IO21_~{CS} | H1.D10 (*D10/~{CS}), U1.21 (GPIO21) |
| 5 | /IO22_SCK | H1.D13 (D13/SCK), U1.22 (GPIO22) |
| 7 | /IO23_PICO | H1.D11 (*D11/PICO), U1.23 (GPIO23) |
| 10 | /IO34 | H1.D8, U1.43 (GPIO34) |
| 9 | /IO35 | H1.D9 (*D9), U1.44 (GPIO35) |
| 3 | 3.3V | H1.3.3V, H1.AREF, H1.IOREF, J1.2 (Pin_2), J1.4 (Pin_4), J11.1 (Pin_1), C6.2, C8.1, C11.1, C12.1, C13.1, C14.1 and 34 more in the pin evidence |
| 4 | GND | D2.2 (GND), H1.GND, J1.6 (Pin_6), J1.7 (Pin_7), J3.GND, J4.GND, J5.4 (Pin_4), J6.2 (Pin_2), J7.1 (-), J10.2 (Pin_2), J11.10 (Pin_10), J11.13 (Pin_13) and 87 more in the pin evidence |

## J6 · Battery rail

VBATT and ground parallel J7 and the battery monitor.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | D2.2 (GND), H1.GND, J1.6 (Pin_6), J1.7 (Pin_7), J3.GND, J4.GND, J5.4 (Pin_4), J7.1 (-), J8.4 (Pin_4), J10.2 (Pin_2), J11.10 (Pin_10), J11.13 (Pin_13) and 87 more in the pin evidence |
| 1 | VBATT | J7.2 (+), C26.1, C33.1, U7.3 (VIN1), U8.2 (CELL), U8.3 (VDD), U9.3 (V_{BAT}) |

## J2 · Analog row

A0 to A5 reach U1 and the corresponding H1 contacts.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | /A0 | H1.A0, U1.49 (ADC0/GPIO40) |
| 5 | /A1 | H1.A1, U1.52 (ADC1/GPIO41) |
| 4 | /A2 | H1.A2, U1.53 (ADC2/GPIO42) |
| 3 | /A3 | H1.A3, U1.54 (ADC3/GPIO43) |
| 2 | /A4 | H1.A4, U1.55 (ADC4/GPIO44) |
| 1 | /A5 | H1.A5, U1.56 (ADC5/GPIO45) |

## J1 · Power and reset

VIN, 5V, 3.3V and reset repeat H1. RGB_DOUT reaches D4.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | /Core/~{RESET} | H1.~{RESET}, U1.35 (RUN), R34.1, SW2.2, TP10.1 |
| 1 | /RGB_DOUT | H1.NC/LEDO, D4.1 (DOUT) |
| 2 | 3.3V | H1.3.3V, H1.AREF, H1.IOREF, J8.3 (Pin_3), J11.1 (Pin_1), C6.2, C8.1, C11.1, C12.1, C13.1, C14.1, C15.1 and 33 more in the pin evidence |
| 4 | 3.3V | H1.3.3V, H1.AREF, H1.IOREF, J8.3 (Pin_3), J11.1 (Pin_1), C6.2, C8.1, C11.1, C12.1, C13.1, C14.1, C15.1 and 33 more in the pin evidence |
| 5 | 5V | H1.5V, C28.1, R23.2, U6.2 (VOUT), U6.7 (VOUT), U7.6 (VIN2), U9.4 (VIN) |
| 6 | GND | D2.2 (GND), H1.GND, J3.GND, J4.GND, J5.4 (Pin_4), J6.2 (Pin_2), J7.1 (-), J8.4 (Pin_4), J10.2 (Pin_2), J11.10 (Pin_10), J11.13 (Pin_13), J11.16 (Pin_16) and 86 more in the pin evidence |
| 7 | GND | D2.2 (GND), H1.GND, J3.GND, J4.GND, J5.4 (Pin_4), J6.2 (Pin_2), J7.1 (-), J8.4 (Pin_4), J10.2 (Pin_2), J11.10 (Pin_10), J11.13 (Pin_13), J11.16 (Pin_16) and 86 more in the pin evidence |
| 8 | VIN | D1.C (K), F1.1, H1.VIN, JP2.1 (A) |

## J9 · Digital row

IO0 TX and IO1 RX join U1. IO28 through IO33 repeat H1. IO28 and IO29 also reach J11.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | /IO0_TXD | H1.D1 (D1/TX), U1.77 (GPIO0) |
| 8 | /IO1_RXD | H1.D0 (D0/RX), U1.78 (GPIO1) |
| 6 | /IO28 | H1.D2, J11.5 (Pin_5), U1.36 (GPIO28) |
| 5 | /IO29 | H1.D3 (*D3), J11.6 (Pin_6), U1.37 (GPIO29) |
| 4 | /IO30 | H1.D4, U1.38 (GPIO30) |
| 3 | /IO31 | H1.D5 (*D5), U1.39 (GPIO31) |
| 2 | /IO32 | H1.D6 (*D6), U1.40 (GPIO32) |
| 1 | /IO33 | H1.D7, U1.42 (GPIO33) |

## H1 · RedBoard expansion

32 through-hole contacts repeat J1, J2, J8 and J9. IO0/1 carry serial, IO4/5 share I2C and IO20 to IO23 expose SPI.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header/redboard`

| Contact | Net | Other contacts on the net |
|---|---|---|
| A0 | /A0 | J2.6 (Pin_6), U1.49 (ADC0/GPIO40) |
| A1 | /A1 | J2.5 (Pin_5), U1.52 (ADC1/GPIO41) |
| A2 | /A2 | J2.4 (Pin_4), U1.53 (ADC2/GPIO42) |
| A3 | /A3 | J2.3 (Pin_3), U1.54 (ADC3/GPIO43) |
| A4 | /A4 | J2.2 (Pin_2), U1.55 (ADC4/GPIO44) |
| A5 | /A5 | J2.1 (Pin_1), U1.56 (ADC5/GPIO45) |
| ~{RESET} | /Core/~{RESET} | J1.3 (Pin_3), U1.35 (RUN), R34.1, SW2.2, TP10.1 |
| D1 | /IO0_TXD | J9.7 (Pin_7), U1.77 (GPIO0) |
| D0 | /IO1_RXD | J9.8 (Pin_8), U1.78 (GPIO1) |
| D18 | /IO4_SDA | J8.2 (Pin_2), J11.2 (Pin_2), J13.3 (Pin_3), R6.1, U1.1 (GPIO4), U8.8 (SDA) |
| D19 | /IO5_SCL | J8.1 (Pin_1), J11.3 (Pin_3), J13.4 (Pin_4), R5.1, U1.2 (GPIO5), U8.7 (SCL) |
| D12 | /IO20_POCI | J8.6 (Pin_6), U1.20 (GPIO20) |
| D10 | /IO21_~{CS} | J8.8 (Pin_8), U1.21 (GPIO21) |
| D13 | /IO22_SCK | J8.5 (Pin_5), U1.22 (GPIO22) |
| D11 | /IO23_PICO | J8.7 (Pin_7), U1.23 (GPIO23) |
| D2 | /IO28 | J9.6 (Pin_6), J11.5 (Pin_5), U1.36 (GPIO28) |
| D3 | /IO29 | J9.5 (Pin_5), J11.6 (Pin_6), U1.37 (GPIO29) |
| D4 | /IO30 | J9.4 (Pin_4), U1.38 (GPIO30) |
| D5 | /IO31 | J9.3 (Pin_3), U1.39 (GPIO31) |
| D6 | /IO32 | J9.2 (Pin_2), U1.40 (GPIO32) |
| D7 | /IO33 | J9.1 (Pin_1), U1.42 (GPIO33) |
| D8 | /IO34 | J8.10 (Pin_10), U1.43 (GPIO34) |
| D9 | /IO35 | J8.9 (Pin_9), U1.44 (GPIO35) |
| NC/LEDO | /RGB_DOUT | J1.1 (Pin_1), D4.1 (DOUT) |
| 3.3V | 3.3V | J1.2 (Pin_2), J1.4 (Pin_4), J8.3 (Pin_3), J11.1 (Pin_1), C6.2, C8.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1 and 32 more in the pin evidence |
| AREF | 3.3V | J1.2 (Pin_2), J1.4 (Pin_4), J8.3 (Pin_3), J11.1 (Pin_1), C6.2, C8.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1 and 32 more in the pin evidence |
| IOREF | 3.3V | J1.2 (Pin_2), J1.4 (Pin_4), J8.3 (Pin_3), J11.1 (Pin_1), C6.2, C8.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1 and 32 more in the pin evidence |
| 5V | 5V | J1.5 (Pin_5), C28.1, R23.2, U6.2 (VOUT), U6.7 (VOUT), U7.6 (VIN2), U9.4 (VIN) |
| GND | GND | D2.2 (GND), J1.6 (Pin_6), J1.7 (Pin_7), J3.GND, J4.GND, J5.4 (Pin_4), J6.2 (Pin_2), J7.1 (-), J8.4 (Pin_4), J10.2 (Pin_2), J11.10 (Pin_10), J11.13 (Pin_13) and 87 more in the pin evidence |
| VIN | VIN | D1.C (K), F1.1, J1.8 (Pin_8), JP2.1 (A) |

## J10 · SWD debug

SW.CLK and SW.DIO share J12. R11 and R12 couple clock and data to U1. Ground is the third contact.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /Core/SW.CLK | J12.1, R11.1 |
| 3 | /Core/SW.DIO | J12.3, R12.1 |
| 2 | GND | D2.2 (GND), H1.GND, J1.6 (Pin_6), J1.7 (Pin_7), J3.GND, J4.GND, J5.4 (Pin_4), J6.2 (Pin_2), J7.1 (-), J8.4 (Pin_4), J11.10 (Pin_10), J11.13 (Pin_13) and 87 more in the pin evidence |

## J5 · USB solder pads

Four solder lands repeat J4 USBC+, USBC-, supply and ground. Check D2 protection. No fitted header is established.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/solder_pad`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | /USBC+ | D2.3 (I/O2), D2.4 (I/O3), J4.A6 (D+), J4.B6 (D+), R3.1 |
| 2 | /USBC- | D2.1 (I/O1), D2.6 (I/O4), J4.A7 (D-), J4.B7 (D-), R4.1 |
| 4 | GND | D2.2 (GND), H1.GND, J1.6 (Pin_6), J1.7 (Pin_7), J3.GND, J4.GND, J6.2 (Pin_2), J7.1 (-), J8.4 (Pin_4), J10.2 (Pin_2), J11.10 (Pin_10), J11.13 (Pin_13) and 87 more in the pin evidence |
| 1 | Net-(D2-VCC) | D2.5 (VCC), F2.1, J4.VBUS |
