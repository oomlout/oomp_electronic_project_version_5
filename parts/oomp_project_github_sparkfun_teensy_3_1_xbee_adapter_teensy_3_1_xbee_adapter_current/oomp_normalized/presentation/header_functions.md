# Teensy 3 1 XBee Adapter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · UART serial

Connect serial transmit and receive lines · Exposes 2, 3, 4, 5, 6, 7/RX3, 8/TX3 and more · connects to JP1 TEENSY-3.1NOSILK / S2 DPDT

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 2 | JP1.2 |
| 5 | 3 | JP1.3 (3*) |
| 6 | 4 | JP1.4 (4*) |
| 7 | 5 | JP1.5 (5*) |
| 8 | 6 | JP1.6 (6*) |
| 9 | 7/RX3 | JP1.7 (7/RX3) |
| 10 | 8/TX3 | JP1.8 (8/TX3) |
| 11 | 9/RX2 | JP1.9 (9*/RX2) |
| 12 | 10/TX2/CS | JP1.10 (10*/TX2/CS) |
| 13 | 11/DOUT | JP1.11 (11/DOUT) |
| 14 | 12/DIN | JP1.12 (12/DIN) |
| 1 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP5.3, JP6.1, JP6.2, JP6.3, JP7.3, JP8.2, JP9.10 (GND), LED1.C and 3 more in the pin evidence |
| 2 | UART_RX | JP1.0 (0/RX1), S2.1 |
| 3 | UART_TX | JP1.1 (1/TX1), S2.4 |

## JP5 · Analog signals

Measure or supply an analog signal · Exposes 3.3V, A14/DAC, GND, PROG, VBAT · connects to JP1 TEENSY-3.1NOSILK

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP1.3.3V, SJ4.3 |
| 5 | A14/DAC | JP1.A14/DAC |
| 3 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP4.1, JP6.1, JP6.2, JP6.3, JP7.3, JP8.2, JP9.10 (GND), LED1.C and 3 more in the pin evidence |
| 4 | PROG | JP1.PROG |
| 1 | VBAT | JP1.VBAT |

## JP6 · Ground access

Connect the common return · Exposes GND

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP4.1, JP5.3, JP7.3, JP8.2, JP9.10 (GND), LED1.C, LED4.C, LED5.C and 1 more in the pin evidence |
| 2 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP4.1, JP5.3, JP7.3, JP8.2, JP9.10 (GND), LED1.C, LED4.C, LED5.C and 1 more in the pin evidence |
| 3 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP4.1, JP5.3, JP7.3, JP8.2, JP9.10 (GND), LED1.C, LED4.C, LED5.C and 1 more in the pin evidence |

## JP8 · External radio supply

EXT_3.3V and ground provide the alternative rail for SJ4. SJ5 links that rail to VIN.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EXT_3.3V | SJ4.1, SJ5.2 |
| 2 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP4.1, JP5.3, JP6.1, JP6.2, JP6.3, JP7.3, JP9.10 (GND), LED1.C and 3 more in the pin evidence |

## JP7 · I²C access

Connect a controller to the clock and data pair · Exposes 3V, 13/SCK, A0/14, A1/15, A2/16, A3/17, A4/18/SDA0 and more · connects to JP1 TEENSY-3.1NOSILK / SJ3 D_RX

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3V | JP1.3V |
| 18 | 13/SCK | JP1.13 (13/SCK) |
| 17 | A0/14 | JP1.14 (A0/14) |
| 16 | A1/15 | JP1.15 (A1/15) |
| 15 | A2/16 | JP1.16 (A2/16) |
| 14 | A3/17 | JP1.17 (A3/17) |
| 13 | A4/18/SDA0 | JP1.18 (A4/18/SDA0) |
| 12 | A5/19/SCL0 | JP1.19 (A5/19/SCL0) |
| 11 | A6/20 | JP1.20 (A6/20*), SJ3.1 |
| 10 | A7/21 | JP1.21 (A7/21*), SJ1.1 |
| 9 | A8/22 | JP1.22 (A8/22*) |
| 8 | A9/23 | JP1.23 (A9/23*) |
| 7 | A10 | JP1.A10 |
| 6 | A11 | JP1.A11 |
| 5 | AREF | JP1.AREF |
| 3 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP2.1, JP4.1, JP5.3, JP6.1, JP6.2, JP6.3, JP8.2, JP9.10 (GND), LED1.C and 3 more in the pin evidence |
| 1 | VIN | JP1.VIN, SJ5.1 |
| 2 | VUSB | JP1.VUSB |

## JP2 · Control and status

Use the control or status pins · Exposes DIO11, DIO12, DTR, GND, IN, OUT, RES and more · connects to JP9 CONN-09042 / S2 DPDT

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | DIO11 | JP9.7 (DIO11) |
| 7 | DIO12 | JP9.4 (DIO12) |
| 2 | DTR | JP9.9 (DTR) |
| 1 | GND | JP1.AGND, JP1.GND, JP1.GND1, JP4.1, JP5.3, JP6.1, JP6.2, JP6.3, JP7.3, JP8.2, JP9.10 (GND), LED1.C and 3 more in the pin evidence |
| 8 | IN | JP9.3 (DIN), LED3.C, S2.5 |
| 9 | OUT | JP9.2 (DOUT), LED2.C, S2.2 |
| 3 | RES | JP9.8 (RES) |
| 6 | RESET | JP9.5 (RESET), S3.1 |
| 5 | RSSI | JP9.6 (RSSI), R4.2 |
| 10 | XBEE_VDD | JP9.1 (VDD), R1.1, R3.1, R11.2, SJ4.2 |

## JP3 · XBee digital I/O

DIO0 to DIO5, DIO9, CTS, RTS and RES2 repeat JP9 contacts.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CTS | JP9.12 (CTS) |
| 10 | DIO0 | JP9.20 (DIO0) |
| 9 | DIO1 | JP9.19 (DIO1) |
| 8 | DIO2 | JP9.18 (DIO2) |
| 7 | DIO3 | JP9.17 (DIO3) |
| 1 | DIO4 | JP9.11 (DIO4) |
| 5 | DIO5 | JP9.15 (DIO5), R2.2 |
| 3 | DIO9 | JP9.13 (DIO9) |
| 4 | RES2 | JP9.14 (RES) |
| 6 | RTS | JP9.16 (RTS) |
