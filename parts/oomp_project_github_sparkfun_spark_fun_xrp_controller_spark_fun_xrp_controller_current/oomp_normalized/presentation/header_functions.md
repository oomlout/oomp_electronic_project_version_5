# Spark Fun XRP Controller · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Right drive and I2C

SDA1 and SCL1 join J13. Check U8 right and motor 4 current, fault and reference paths. GPIO24 and GPIO25 join J18.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 14 | GPIO24/ENCODER_RA | U1.25 (GPIO24), J18.4 (Pin_4) |
| 15 | GPIO25/ENCODER_RB | U1.26 (GPIO25), J18.5 (Pin_5) |
| 16 | GPIO32/MOTOR_R_IN1 | U1.40 (GPIO32), U8.7 (BIN1) |
| 17 | GPIO33/MOTOR_R_IN2 | U1.42 (GPIO33), U8.8 (BIN2) |
| 1 | GPIO36/USER_BUTTON | U1.45 (GPIO36), C31.1, R21.1, SW4.2 |
| 6 | GPIO38/SDA1 | U1.47 (GPIO38), R14.1, U6.14 (SDA), J13.3 (Pin_3) |
| 7 | GPIO39/SCL1 | U1.48 (GPIO39), R15.2, U6.13 (SCL), J13.4 (Pin_4) |
| 9 | GPIO42/CURRENT_M4 | U1.53 (ADC2/GPIO42), JP12.2 (B) |
| 10 | GPIO43/CURRENT_MR | U1.54 (ADC3/GPIO43), JP13.2 (B) |
| 5 | IMU_INT1 | U6.4 (INT1) |
| 4 | IMU_INT2 | U6.9 (INT2) |
| 19 | MOTOR_R/4_VREF | JP9.2 (B), U8.15 (VREF) |
| 20 | MOTOR_R/4_~{FAULT} | R49.2, U8.6 (~{FAULT}) |
| 11 | RADIO_GPIO1 | U9.C4 (GPIO1) |
| 12 | RADIO_GPIO2 | U9.C3 (GPIO2) |
| 2 | ~{BOOTSEL} | R20.1, SW3.2 |

## J5 · Servo and range I/O

I2C0 joins J14. GPIO0 and GPIO1 join the J15 sensor. GPIO6 to GPIO9 serve the servo rows. GPIO10/11 reach U8.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 1 | GPIO0/DIST_TRIG | U1.77 (GPIO0), J15.3 (Pin_3) |
| 2 | GPIO1/DIST_ECHO | U1.78 (GPIO1), J15.4 (Pin_4) |
| 4 | GPIO2/ENCODER_4A | U1.79 (GPIO2), J19.4 (Pin_4) |
| 5 | GPIO3/ENCODER_4B | U1.80 (GPIO3), J19.5 (Pin_5) |
| 6 | GPIO4/SDA0 | U1.1 (GPIO4), R16.1, J14.3 (Pin_3) |
| 7 | GPIO5/SCL0 | U1.2 (GPIO5), R17.2, J14.4 (Pin_4) |
| 9 | GPIO6/SERVO_1 | U1.3 (GPIO6), J8.3 (Pin_3) |
| 10 | GPIO7/SERVO_3 | U1.4 (GPIO7), J10.3 (Pin_3) |
| 11 | GPIO8/SERVO_4 | U1.6 (GPIO8), J11.3 (Pin_3) |
| 12 | GPIO9/SERVO_2 | U1.7 (GPIO9), J9.3 (Pin_3) |
| 14 | GPIO10/MOTOR_4_IN1 | U1.8 (GPIO10), U8.13 (AIN2) |
| 15 | GPIO11/MOTOR_4_IN2 | U1.9 (GPIO11), U8.14 (AIN1) |
| 16 | GPIO12 | U1.11 (GPIO12) |
| 17 | GPIO13 | U1.12 (GPIO13) |
| 19 | GPIO14 | U1.13 (GPIO14) |
| 20 | GPIO15 | U1.14 (GPIO15) |

## J10 · Servo 3

GPIO7 on U1 and J5 carries SERVO_3 alongside 5V and ground.

[Highlight B86](functional_blocks.html#B86) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C23.1, C24.1, C25.1, L2.2, Q7.1 (E), Q8.3 (D), R8.2, R12.2, C38.1, C39.1, C40.1, C41.1 and 4 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 119 more in the pin evidence |
| 3 | GPIO7/SERVO_3 | U1.4 (GPIO7), J5.10 (Pin_10) |

## J11 · Servo 4

GPIO8 on U1 and J5 carries SERVO_4 alongside 5V and ground.

[Highlight B87](functional_blocks.html#B87) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C23.1, C24.1, C25.1, L2.2, Q7.1 (E), Q8.3 (D), R8.2, R12.2, C38.1, C39.1, C40.1, C41.1 and 4 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 119 more in the pin evidence |
| 3 | GPIO8/SERVO_4 | U1.6 (GPIO8), J5.11 (Pin_11) |

## J8 · Servo 1

GPIO6 on U1 and J5 carries SERVO_1 alongside 5V and ground.

[Highlight B88](functional_blocks.html#B88) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C23.1, C24.1, C25.1, L2.2, Q7.1 (E), Q8.3 (D), R8.2, R12.2, C38.1, C39.1, C40.1, C41.1 and 4 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 119 more in the pin evidence |
| 3 | GPIO6/SERVO_1 | U1.3 (GPIO6), J5.9 (Pin_9) |

## J9 · Servo 2

GPIO9 on U1 and J5 carries SERVO_2 alongside 5V and ground.

[Highlight B89](functional_blocks.html#B89) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C23.1, C24.1, C25.1, L2.2, Q7.1 (E), Q8.3 (D), R8.2, R12.2, C38.1, C39.1, C40.1, C41.1 and 4 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 119 more in the pin evidence |
| 3 | GPIO9/SERVO_2 | U1.7 (GPIO9), J5.12 (Pin_12) |

## J6 · Motor 3 and sensing

GPIO20 to GPIO22 serve motor 3 and encoder A. GPIO44/45 join J12. Check RUN, ADC_VREF and separate supplies.

[Highlight B90](functional_blocks.html#B90) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C15.1, C19.1, C20.1 and 44 more in the pin evidence |
| 4 | 3V3_EN | R46.2, U5.3 (EN) |
| 6 | ADC_VREF | C13.1, R1.1, U1.59 (ADC_AVDD) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 20 | GPIO16 | U1.16 (GPIO16) |
| 19 | GPIO17 | U1.17 (GPIO17) |
| 17 | GPIO18 | U1.18 (GPIO18) |
| 16 | GPIO19 | U1.19 (GPIO19) |
| 15 | GPIO20/MOTOR_3_IN1 | U1.20 (GPIO20), U7.7 (BIN1) |
| 14 | GPIO21/MOTOR_3_IN2 | U1.21 (GPIO21), U7.8 (BIN2) |
| 12 | GPIO22/ENCODER_3A | U1.22 (GPIO22), J17.4 (Pin_4) |
| 10 | GPIO44/LINE_L | U1.55 (ADC4/GPIO44), J12.3 (Pin_3) |
| 9 | GPIO45/LINE_R | U1.56 (ADC5/GPIO45), J12.4 (Pin_4) |
| 7 | GPIO46/VIN_MEAS | U1.57 (ADC6/GPIO46), JP14.2 (B) |
| 11 | RUN | U1.35 (RUN), R18.2 |
| 2 | VSYS | C26.1, Q5.4 (E), Q6.2 (S), Q7.4 (E), Q8.2 (S), R46.1, U5.1 (VIN) |
| 1 | VUSB | Q3.1 (E), Q4.3 (D), Q5.1 (E), Q6.3 (D), F2.2 |

## J7 · Left drive and power

GPIO30/31 join J16. Check U7 motor current, fault and reference paths. D4 drives NEOPIXEL_OUT. Verify VIN_EN and rails.

[Highlight B91](functional_blocks.html#B91) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 5V | C23.1, C24.1, C25.1, L2.2, Q7.1 (E), Q8.3 (D), R8.2, R12.2, C38.1, C39.1, C40.1, C41.1 and 4 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 116 more in the pin evidence |
| 12 | GPIO23/ENCODER_3B | U1.23 (GPIO23), J17.5 (Pin_5) |
| 17 | GPIO30/ENCODER_LA | U1.38 (GPIO30), J16.4 (Pin_4) |
| 16 | GPIO31/ENCODER_LB | U1.39 (GPIO31), J16.5 (Pin_5) |
| 15 | GPIO34/MOTOR_L_IN1 | U1.43 (GPIO34), U7.13 (AIN2) |
| 14 | GPIO35/MOTOR_L_IN2 | U1.44 (GPIO35), U7.14 (AIN1) |
| 10 | GPIO40/CURRENT_ML | U1.49 (ADC0/GPIO40), JP10.2 (B) |
| 9 | GPIO41/CURRENT_M3 | U1.52 (ADC1/GPIO41), JP11.2 (B) |
| 20 | MOTOR_L/3_VREF | JP8.2 (B), U7.15 (VREF) |
| 19 | MOTOR_L/3_~{FAULT} | R48.2, U7.6 (~{FAULT}) |
| 7 | NEOPIXEL_OUT | D4.1 (DOUT) |
| 11 | POWER_GOOD | U4.5 (PG), D6.1 (K) |
| 1 | VBATT | Q1.1 (E), Q2.3 (D), F1.2, JP3.2 (B) |
| 5 | VIN | C21.1, Q9.3 (D), U4.1 (VIN), U4.2 (EN), C32.1, C33.1, C34.1, C35.1, C36.1, C37.1, R22.2, R47.2 and 2 more in the pin evidence |
| 2 | VRAW | Q1.4 (E), Q2.2 (S), Q3.4 (E), Q4.2 (S), Q9.2 (S), R38.2 |
| 4 | ~{VIN_EN} | R39.1, SW1.2 |

## J3 · SWD debug

SWDCLK and SWDIO reach U1 with a ground return. The row omits a supply contact.

[Highlight B92](functional_blocks.html#B92) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 119 more in the pin evidence |
| 1 | SWDCLK | U1.33 (SWCLK) |
| 3 | SWDIO | U1.34 (SWDIO) |
