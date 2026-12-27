# Adafruit Crickit for microbit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## SERVO0 · Servo channels

SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 2 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 5 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 8 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 12 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 66 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 66 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 66 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 66 more in the pin evidence |
| 1 | SERVO1 | IC1.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 4 | SERVO2 | IC1.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 7 | SERVO3 | IC1.24 (PA15/I15/SERCOM2+4.3) |
| 10 | SERVO4 | IC1.23 (PA14/I14/SERCOM2+4.2) |

## GPIO1 · Analog I/O

ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 14 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 17 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 2 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 20 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 23 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 5 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 8 | 3.3V | C7.1, C16.1, C17.1, C18.1, D1.A, FB1.1 (P$1), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) |
| 1 | ANALOG1 | IC1.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 4 | ANALOG2 | IC1.4 (PA03/EINT3/VREFA/AIN1) |
| 7 | ANALOG3 | IC1.7 (PB08/I8/AIN2/SERCOM4.0) |
| 10 | ANALOG4 | IC1.8 (PB09/I9/AIN3/SERCOM4.1) |
| 13 | ANALOG5 | IC1.16 (PA11/I11/AIN19/SERCOM0+2.3/I2SF0) |
| 16 | ANALOG6 | IC1.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 19 | ANALOG7 | IC1.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 22 | ANALOG8 | IC1.13 (PA08/I2C/AIN16/SERCOM0+2.0/I2SD1) |
| 12 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 15 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 18 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 21 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 24 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |

## JP1 · Microbit expansion

Contacts 0 through 16 repeat MB1. Check shared loads and fitted links.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 16 | #0 | MB1.P$2 (PAD1/AIN2/P0.01), MB1.P$3 (PAD1/AIN2/P0.01), MB1.P$4 (PAD1/AIN2/P0.01), MB1.P$5 (PAD1/AIN2/P0.01), R19.1 |
| 11 | #1 | MB1.P$10 (PAD2/AIN3/P0.02), MB1.P$11 (PAD2/AIN3/P0.02), MB1.P$12 (PAD2/AIN3/P0.02), MB1.P$13 (PAD2/AIN3/P0.02) |
| 5 | #2 | MB1.P$19 (PAD3/AIN4/P0.03), MB1.P$20 (PAD3/AIN4/P0.03), MB1.P$21 (PAD3/AIN4/P0.03), MB1.P$22 (PAD3/AIN4/P0.03) |
| 17 | #3 | MB1.P$1 (#3/LEDCOL1/AIN5/P0.04) |
| 15 | #4 | MB1.P$6 (#4/LEDCOL2/AIN6/P0.05) |
| 14 | #5 | MB1.P$7 (#5/BUTTON_A/P0.17) |
| 13 | #6 | MB1.P$8 (#6/LEDCOL9/P0.12) |
| 12 | #7 | MB1.P$9 (#7/LEDCOL8/P0.11) |
| 10 | #8 | MB1.P$14 (#8/P0.18) |
| 9 | #9 | MB1.P$15 (#9/LEDCOL7/P0.10) |
| 8 | #10 | MB1.P$16 (#10/LEDCOL3/AIN7/P0.06) |
| 7 | #11 | MB1.P$17 (#11/BUTTON_B/AIN0/P0.26) |
| 6 | #12 | MB1.P$18 (#12/P0.20) |
| 4 | #13 | MB1.P$23 (#13/SCK/P0.23) |
| 3 | #14 | MB1.P$24 (#14/MISO/P0.22) |
| 2 | #15 | MB1.P$25 (#15/MOSI/P0.21) |
| 1 | #16 | MB1.P$26 (#16/P0.16), SJ2.3 |

## JP5 · Interrupt tap

IRQ reaches the SAMD21 at IC1. The pin has no separate return.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IRQ | IC1.41 (PA28/I8) |

## JP3 · Microbit I2C

SCL and SDA repeat MB1 on the IC1 control bus.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | IC1.2 (PA01/EINT1/SERCOM1.1), MB1.P$33 (#19/SCL/P0.00), R6.1 |
| 1 | SDA | IC1.1 (PA00/EINT0/SERCOM1.0), MB1.P$34 (#20/SDA/P0.30), R5.1 |

## JP4 · Microbit supply

+3V and ground join MB1. D1 separates the 3.3V supply.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V | D1.C, MB1.P$27 (+3.3V), MB1.P$28 (+3.3V), MB1.P$29 (+3.3V), MB1.P$30 (+3.3V), MB1.P$31 (+3.3V), MB1.P$32 (+3.3V) |
| 1 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 69 more in the pin evidence |
