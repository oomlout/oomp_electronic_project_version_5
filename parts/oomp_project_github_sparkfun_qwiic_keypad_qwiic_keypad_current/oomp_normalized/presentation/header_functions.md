# Qwiic keypad · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, I2C0.2, J2.2, J4.2, J6.2, R1.2, R4.2, R6.2, U1.1 (VCC) |
| 1 | GND | C4.2, D1.C, J2.1, J4.1, J6.6, JP4.1, U1.14 (GND) |
| 4 | SCL | J2.4, J4.4, J6.3, R3.1, U1.9 ((SCL/SCK/ADC4)PA4) |
| 3 | SDA | J2.3, J4.3, J6.4, R2.1, U1.7 ((TX/SDA/MOSI/ADC6)PA6) |

## J1 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U1 ATTINY84

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R4.1, U1.6 ((ADC7)PA7) |

## J5 · Control and status

Use the control or status pins · Exposes ~{RST} · connects to J6 AVR_SPI_PROG_3X2TESTPOINTS / R1 4.7k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RST} | J6.5, R1.1, U1.4 ((~{RESET})PB3) |

## J8 · Keypad signal access

Access the numbered keypad lines on the ATtiny84, including MISO/6.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1 | U1.13 ((ADC0)PA0) |
| 2 | 2 | U1.12 ((ADC1)PA1) |
| 3 | 3 | U1.11 ((ADC2)PA2) |
| 4 | 4 | U1.10 ((ADC3)PA3) |
| 5 | 5 | U1.5 ((INT0)PB2) |
| 7 | 7 | U1.2 ((XTAL1)PB0) |
| 6 | MISO/6 | J6.1, U1.8 ((RX/MISO/ADC5)PA5) |
