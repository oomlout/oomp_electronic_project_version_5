# Adafruit Crickit HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## SERVO0 · Servo channels

SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C1.1, C4.1, C9.+, C10.+, D1.A, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C23.1 and 6 more in the pin evidence |
| 2 | 5.0V | C1.1, C4.1, C9.+, C10.+, D1.A, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C23.1 and 6 more in the pin evidence |
| 5 | 5.0V | C1.1, C4.1, C9.+, C10.+, D1.A, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C23.1 and 6 more in the pin evidence |
| 8 | 5.0V | C1.1, C4.1, C9.+, C10.+, D1.A, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C23.1 and 6 more in the pin evidence |
| 12 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 77 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 77 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 77 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 77 more in the pin evidence |
| 1 | SERVO1 | IC1.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 4 | SERVO2 | IC1.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 7 | SERVO3 | IC1.24 (PA15/I15/SERCOM2+4.3) |
| 10 | SERVO4 | IC1.23 (PA14/I14/SERCOM2+4.2) |

## GPIO1 · Analog I/O

ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 14 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 17 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 2 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 20 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 23 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 5 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 8 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 1 | ANALOG1 | IC1.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 4 | ANALOG2 | IC1.4 (PA03/EINT3/VREFA/AIN1) |
| 7 | ANALOG3 | IC1.7 (PB08/I8/AIN2/SERCOM4.0) |
| 10 | ANALOG4 | IC1.8 (PB09/I9/AIN3/SERCOM4.1) |
| 13 | ANALOG5 | IC1.16 (PA11/I11/AIN19/SERCOM0+2.3/I2SF0) |
| 16 | ANALOG6 | IC1.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 19 | ANALOG7 | IC1.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 22 | ANALOG8 | IC1.13 (PA08/I2C/AIN16/SERCOM0+2.0/I2SD1) |
| 12 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 15 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 18 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 21 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 24 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 73 more in the pin evidence |

## JP1 · Coprocessor reset

SEESAW_RESET joins IC1, SW1 and R17.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SEESAW_RESET | C20.1, IC1.40 (/RESET), R17.1, SW1.B (S), SW1.B' (S1), TP3.TP |

## JP5 · Interrupt tap

IRQ reaches the SAMD21 at IC1. The pin has no separate return.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IRQ | IC1.41 (PA28/I8) |

## RPI1 · Pi robotics host

PI_SCL, PI_SDA, PI_RX and PI_TX reach IC1. BCLK, LRCLK and DIN feed U3. Check paired contacts and PI_5V.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 38 | DNC | — |
| S38 | DNC | — |
| 14 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 20 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 25 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 30 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 34 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 39 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S14 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S20 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S25 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S30 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S34 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S39 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| S9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 12 | I2S_BCLK | U3.16 (BCLK) |
| S12 | I2S_BCLK | U3.16 (BCLK) |
| 40 | I2S_DIN | U3.1 (DIN) |
| S40 | I2S_DIN | U3.1 (DIN) |
| 35 | I2S_LRCLK | U3.14 (LRCLK) |
| S35 | I2S_LRCLK | U3.14 (LRCLK) |
| 24 | — | — |
| S24 | — | — |
| 26 | — | — |
| S26 | — | — |
| 28 | — | — |
| S28 | — | — |
| 27 | — | — |
| S27 | — | — |
| 7 | — | — |
| S7 | — | — |
| 29 | — | — |
| S29 | — | — |
| 31 | — | — |
| S31 | — | — |
| 32 | — | — |
| S32 | — | — |
| 33 | — | — |
| S33 | — | — |
| 36 | N$2 | SJ1.1 |
| S36 | N$2 | SJ1.1 |
| 11 | — | — |
| S11 | — | — |
| 15 | — | — |
| S15 | — | — |
| 16 | — | — |
| S16 | — | — |
| 18 | — | — |
| S18 | — | — |
| 22 | — | — |
| S22 | — | — |
| 37 | — | — |
| S37 | — | — |
| 13 | — | — |
| S13 | — | — |
| 21 | — | — |
| S21 | — | — |
| 19 | — | — |
| S19 | — | — |
| 23 | — | — |
| S23 | — | — |
| 1 | PI_3.3V | — |
| 17 | PI_3.3V | — |
| S1 | PI_3.3V | — |
| S17 | PI_3.3V | — |
| 2 | PI_5V | D1.C, D4.C |
| 4 | PI_5V | D1.C, D4.C |
| S2 | PI_5V | D1.C, D4.C |
| S4 | PI_5V | D1.C, D4.C |
| 10 | PI_RX | IC1.47 (PB02/I2/AIN10/SERCOM5.0) |
| S10 | PI_RX | IC1.47 (PB02/I2/AIN10/SERCOM5.0) |
| 5 | PI_SCL | IC1.2 (PA01/EINT1/SERCOM1.1) |
| S5 | PI_SCL | IC1.2 (PA01/EINT1/SERCOM1.1) |
| 3 | PI_SDA | IC1.1 (PA00/EINT0/SERCOM1.0) |
| S3 | PI_SDA | IC1.1 (PA00/EINT0/SERCOM1.0) |
| 8 | PI_TX | IC1.38 (PB23/I7/SERCOM5.3) |
| S8 | PI_TX | IC1.38 (PB23/I7/SERCOM5.3) |
