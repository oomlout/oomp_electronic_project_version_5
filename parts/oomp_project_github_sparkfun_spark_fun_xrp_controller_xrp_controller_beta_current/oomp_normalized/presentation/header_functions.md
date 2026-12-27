# XRP Controller Beta · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J7 · Servo outputs

5V to C11. GND to MOT_PWR0. RP_IO16/S1_OUT to U1.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C11.1, C12.1, C13.1, D2.A, J8.2, L1.P$2 (2), Q5.3 (D), Q7.1 (E), R5.2 |
| 1 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 51 more in the pin evidence |
| 3 | RP_IO16/S1_OUT | U1.21 (GPIO16) |

## J8 · Servo outputs

5V to C11. GND to MOT_PWR0. RP_IO17/S2_OUT to U1.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C11.1, C12.1, C13.1, D2.A, J7.2, L1.P$2 (2), Q5.3 (D), Q7.1 (E), R5.2 |
| 3 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 51 more in the pin evidence |
| 1 | RP_IO17/S2_OUT | U1.22 (GPIO17) |

## U1 · Pico W host

IO18 and IO19 carry SDA and SCL. Encoder pairs and motor controls share the host with IO16 and IO17 servo outputs.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header/pico`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 36 | 3.3V | C1.1, C2.1, C4.1, C6.1, D1.A, I2C0.2, IMU_ADR0.2, J3.3, J4.3, J5.3, J6.3, J9.2 and 11 more in the pin evidence |
| 46 | BOOTSEL | TP37.1 |
| 13 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 23 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 28 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 33 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 38 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 41 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 48 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| A | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| B | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| C | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| D | GND | C1.2, C2.2, C3.-, C4.2, C5.-, C6.2, C7.2, C8.2, C9.2, C12.2, C13.2, C14.2 and 38 more in the pin evidence |
| 40 | Net-(U1-VBUS) | VUSB0.2 |
| 1 | RP_IO0/ENC_3_A | J3.4, TP1.1 |
| 2 | RP_IO1/ENC_3_B | J3.5, TP2.1 |
| 4 | RP_IO2/MOT_3_PH | TP3.1, U5.8 (BIN1/PH) |
| 5 | RP_IO3/MOT_3_EN | TP4.1, U5.7 (BIN2/EN) |
| 6 | RP_IO4/ENC_L_A | J4.4, TP5.1 |
| 7 | RP_IO5/ENC_L_B | J4.5, TP6.1 |
| 9 | RP_IO6/MOT_L_PH | TP7.1, U5.10 (AIN1/PH) |
| 10 | RP_IO7/MOT_L_EN | TP8.1, U5.9 (AIN2/EN) |
| 11 | RP_IO8/ENC_4_A | J6.4, TP9.1 |
| 12 | RP_IO9/ENC_4_B | J6.5, TP10.1 |
| 14 | RP_IO10/MOT_4_PH | TP11.1, U6.10 (AIN1/PH) |
| 15 | RP_IO11/MOT_4_EN | TP12.1, U6.9 (AIN2/EN) |
| 16 | RP_IO12/ENC_R_A | J5.4, TP13.1 |
| 17 | RP_IO13/ENC_R_B | J5.5, TP14.1 |
| 19 | RP_IO14/MOT_R_PH | TP15.1, U6.8 (BIN1/PH) |
| 20 | RP_IO15/MOT_R_EN | TP16.1, U6.7 (BIN2/EN) |
| 21 | RP_IO16/S1_OUT | J7.3 |
| 22 | RP_IO17/S2_OUT | J8.1 |
| 24 | RP_IO18/SDA | J9.3, R1.1, TP17.1, U4.14 (SDA) |
| 25 | RP_IO19/SCL | J9.4, R2.2, TP18.1, U4.13 (SCL) |
| 26 | RP_IO20/RANGE_TRIG | J12.3, TP19.1 |
| 27 | RP_IO21/RANGE_ECHO | J12.4, TP20.1 |
| 29 | RP_IO22/USER_BTN | J13.3, TP21.1, USER_BTN0.2 |
| 31 | RP_IO26/LINE_L | J14.3, TP22.1 |
| 32 | RP_IO27/LINE_R | J14.4, TP23.1 |
| 34 | RP_IO28/VIN_MEAS | J13.4, TP24.1, VIN_MEAS0.1 |
| 39 | V_SYS | Q5.2 (S), Q7.4 (E) |
| 37 | unconnected-(U1-3V3_EN-Pad37) | — |
| 35 | unconnected-(U1-ADC_VREF-Pad35) | — |
| 47 | unconnected-(U1-SWCLK-Pad47) | — |
| 49 | unconnected-(U1-SWDIO-Pad49) | — |
| 43 | unconnected-(U1-TP_USB_D+-Pad43) | — |
| 42 | unconnected-(U1-TP_USB_D--Pad42) | — |
| 45 | unconnected-(U1-TP_WL_GPIO0-Pad45) | — |
| 44 | unconnected-(U1-TP_WL_GPIO1-Pad44) | — |
| 30 | ~{RP_RESET} | C14.1, RESET0.3 (2), RESET0.4 (2) |
