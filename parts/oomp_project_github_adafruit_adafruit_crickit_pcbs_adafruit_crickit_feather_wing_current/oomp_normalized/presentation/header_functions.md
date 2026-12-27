# Adafruit Crickit Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## SERVO0 · Servo channels

SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 2 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 5 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 8 | 5.0V | C1.1, C4.1, C9.+, C10.+, IC4.5 (OUT), R2.1, C6.1, IC2.9 (CD+), JP2.P5 (5), U2.12 (VM), C15.1, IC3.5 (VCC) and 3 more in the pin evidence |
| 12 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 62 more in the pin evidence |
| 1 | SERVO1 | U$4.26 (PA17/I2C/I1/SERCOM1+3.1) |
| 4 | SERVO2 | U$4.25 (PA16/I2C/I0/SERCOM1+3.0) |
| 7 | SERVO3 | U$4.24 (PA15/I15/SERCOM2+4.3) |
| 10 | SERVO4 | U$4.23 (PA14/I14/SERCOM2+4.2) |

## GPIO0 · Analog I/O

ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 14 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 17 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 2 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 20 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 23 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 5 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 8 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT) and 1 more in the pin evidence |
| 1 | ANALOG1 | U$4.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 4 | ANALOG2 | U$4.4 (PA03/EINT3/VREFA/AIN1) |
| 7 | ANALOG3 | U$4.7 (PB08/I8/AIN2/SERCOM4.0) |
| 10 | ANALOG4 | U$4.8 (PB09/I9/AIN3/SERCOM4.1) |
| 13 | ANALOG5 | U$4.16 (PA11/I11/AIN19/SERCOM0+2.3/I2SF0) |
| 16 | ANALOG6 | U$4.15 (PA10/I10/AIN18/SERCOM0+2.2/I2SCK) |
| 19 | ANALOG7 | U$4.14 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 22 | ANALOG8 | U$4.13 (PA08/I2C/AIN16/SERCOM0+2.0/I2SD1) |
| 12 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 15 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 18 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 21 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 24 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 6 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |
| 9 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 58 more in the pin evidence |

## JP4 · Feather power row

SCL and SDA join IC1 and MS2. Check ENABLE, USB and VBAT on separate contacts.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ENABLE | MS2.27 (EN), MS2.27' (EN), ON/OFF0.P2, R8.2, U1.3 (EN) |
| 6 | L | MS2.23 (GPIO11), MS2.23' (GPIO11) |
| 5 | M | MS2.24 (GPIO12), MS2.24' (GPIO12) |
| 4 | N | MS2.25 (GPIO13), MS2.25' (GPIO13) |
| 7 | N$6 | MS2.22 (GPIO10), MS2.22' (GPIO10) |
| 8 | N$7 | MS2.21 (GPIO9), MS2.21' (GPIO9) |
| 9 | N$9 | MS2.20 (GPIO6), MS2.20' (GPIO6) |
| 10 | N$10 | MS2.19 (GPIO5), MS2.19' (GPIO5) |
| 11 | SCL | MS2.18 (GPIOSCL), MS2.18' (GPIOSCL), R6.1, U$4.2 (PA01/EINT1/SERCOM1.1) |
| 12 | SDA | MS2.17 (GPIOSDA), MS2.17' (GPIOSDA), R5.1, U$4.1 (PA00/EINT0/SERCOM1.0) |
| 3 | USB | MS2.26 (USB), MS2.26' (USB) |
| 1 | VBAT | MS2.28 (VBAT), MS2.28' (VBAT) |

## JP3 · Feather signal row

SCLK, MISO, MOSI, RX and TX repeat MS2. AUDIO_OUT reaches JP1. AREF, reset and 3.3V share the row.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), MS2.2 (3V), MS2.2' (3V), R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP) and 8 more in the pin evidence |
| 14 | AREF | MS2.3 (AREF), MS2.3' (AREF) |
| 12 | AUDIO_OUT | MS2.5 (GPIOA0), MS2.5' (GPIOA0), JP1.2 |
| 11 | B | MS2.6 (GPIOA1), MS2.6' (GPIOA1) |
| 10 | C | MS2.7 (GPIOA2), MS2.7' (GPIOA2) |
| 9 | D | MS2.8 (GPIOA3), MS2.8' (GPIOA3) |
| 8 | E | MS2.9 (GPIOA4), MS2.9' (GPIOA4) |
| 7 | F | MS2.10 (GPIOA5), MS2.10' (GPIOA5) |
| 1 | G | MS2.16 (NC), MS2.16' (NC) |
| 13 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 65 more in the pin evidence |
| 4 | MISO | MS2.13 (GPIOMISO), MS2.13' (GPIOMISO) |
| 5 | MOSI | MS2.12 (GPIOMOSI), MS2.12' (GPIOMOSI) |
| 3 | RX | MS2.14 (GPIORX), MS2.14' (GPIORX) |
| 6 | SCLK | MS2.11 (GPIOSCK), MS2.11' (GPIOSCK) |
| 2 | TX | MS2.15 (GPIOTX), MS2.15' (GPIOTX) |
| 16 | !RESET | MS2.1 (~{RESET}), MS2.1' (~{RESET}), SJ1.2, SW1.B (S), SW1.B' (S1) |

## JP5 · Interrupt tap

IRQ reaches the SAMD21 at IC1. The pin has no separate return.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IRQ | U$4.41 (PA28/I8) |

## JP1 · Audio link

The two pads expose AUDIO_OUT from the Feather and AUDIO on the amplifier side. Verify the fitted link.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AUDIO | VR2.3 (E) |
| 2 | AUDIO_OUT | JP3.12, MS2.5 (GPIOA0), MS2.5' (GPIOA0) |

## MS2 · Feather host

SCL and SDA reach IC1. SPI and UART repeat on JP3. JP1 exposes AUDIO_OUT. Check VBAT and USB separately.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP), GPIO0.11 and 7 more in the pin evidence |
| 2' | 3.3V | C7.1, C16.1, C17.1, C18.1, FB1.1 (P$1), JP3.15, R5.2, R6.2, R15.1, U1.5 (OUT), U2.1 (NSLEEP), GPIO0.11 and 7 more in the pin evidence |
| 3 | AREF | JP3.14 |
| 3' | AREF | JP3.14 |
| 5 | AUDIO_OUT | JP3.12, JP1.2 |
| 5' | AUDIO_OUT | JP3.12, JP1.2 |
| 6 | B | JP3.11 |
| 6' | B | JP3.11 |
| 7 | C | JP3.10 |
| 7' | C | JP3.10 |
| 8 | D | JP3.9 |
| 8' | D | JP3.9 |
| 9 | E | JP3.8 |
| 9' | E | JP3.8 |
| 27 | ENABLE | JP4.2, ON/OFF0.P2, R8.2, U1.3 (EN) |
| 27' | ENABLE | JP4.2, ON/OFF0.P2, R8.2, U1.3 (EN) |
| 10 | F | JP3.7 |
| 10' | F | JP3.7 |
| 16 | G | JP3.1 |
| 16' | G | JP3.1 |
| 4 | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 64 more in the pin evidence |
| 4' | GND | C1.2, C2.1, C3.2, C4.2, C7.2, C8.2, C9.-, C10.-, C11.2, C12.2, C16.2, C17.2 and 64 more in the pin evidence |
| 23 | L | JP4.6 |
| 23' | L | JP4.6 |
| 24 | M | JP4.5 |
| 24' | M | JP4.5 |
| 13 | MISO | JP3.4 |
| 13' | MISO | JP3.4 |
| 12 | MOSI | JP3.5 |
| 12' | MOSI | JP3.5 |
| 25 | N | JP4.4 |
| 25' | N | JP4.4 |
| 22 | N$6 | JP4.7 |
| 22' | N$6 | JP4.7 |
| 21 | N$7 | JP4.8 |
| 21' | N$7 | JP4.8 |
| 20 | N$9 | JP4.9 |
| 20' | N$9 | JP4.9 |
| 19 | N$10 | JP4.10 |
| 19' | N$10 | JP4.10 |
| 14 | RX | JP3.3 |
| 14' | RX | JP3.3 |
| 18 | SCL | JP4.11, R6.1, U$4.2 (PA01/EINT1/SERCOM1.1) |
| 18' | SCL | JP4.11, R6.1, U$4.2 (PA01/EINT1/SERCOM1.1) |
| 11 | SCLK | JP3.6 |
| 11' | SCLK | JP3.6 |
| 17 | SDA | JP4.12, R5.1, U$4.1 (PA00/EINT0/SERCOM1.0) |
| 17' | SDA | JP4.12, R5.1, U$4.1 (PA00/EINT0/SERCOM1.0) |
| 15 | TX | JP3.2 |
| 15' | TX | JP3.2 |
| 26 | USB | JP4.3 |
| 26' | USB | JP4.3 |
| 28 | VBAT | JP4.1 |
| 28' | VBAT | JP4.1 |
| 1 | !RESET | JP3.16, SJ1.2, SW1.B (S), SW1.B' (S1) |
| 1' | !RESET | JP3.16, SJ1.2, SW1.B (S), SW1.B' (S1) |
