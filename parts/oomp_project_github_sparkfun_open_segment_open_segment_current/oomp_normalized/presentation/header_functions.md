# Open Segment · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I2C, SPI and UART

Access SDA/SCL, SCK/SDI/SDO and RXI/TXO alongside RAW, ground and slave select.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | GND | C1.1, C4.1, C10.2, C13.C (-), C19.C (-), JP1.GND (6), JP9.1, JP10.1, JP11.2, JP12.1, LED1.C, Q9.2 (E) and 9 more in the pin evidence |
| 10 | RAW | C19.A (+), JP11.1, JP12.2, U1.1 (IN), U1.3 (EN) |
| 7 | RXI | JP1.TXO (3), JP11.3, U2.30 (PD0(RXD)) |
| 1 | SCK | U2.17 (PB5(SCK)) |
| 6 | SCL | JP13.2, U2.28 (PC5(ADC5/SCL)) |
| 5 | SDA | JP13.1, U2.27 (PC4(ADC4/SDA)) |
| 3 | SDI | U2.15 (PB3(MOSI/OC2)) |
| 2 | SDO | U2.16 (PB4(MISO)) |
| 8 | TXO | JP1.RXI (2), U2.31 (PD1(TXD)) |
| 4 | ~{SS} | U2.14 (PB2(SS/OC1B)) |

## JP10 · A7 analog access

A7 reaches the corresponding AVR analog channel.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A7 | U2.22 (ADC7) |
| 1 | GND | C1.1, C4.1, C10.2, C13.C (-), C19.C (-), JP1.GND (6), JP2.9, JP9.1, JP11.2, JP12.1, LED1.C, Q9.2 (E) and 9 more in the pin evidence |

## JP12 · Power rails

Exposes GND, RAW

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C4.1, C10.2, C13.C (-), C19.C (-), JP1.GND (6), JP2.9, JP9.1, JP10.1, JP11.2, LED1.C, Q9.2 (E) and 9 more in the pin evidence |
| 2 | RAW | C19.A (+), JP2.10, JP11.1, U1.1 (IN), U1.3 (EN) |

## JP13 · I²C access

Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to U2 ATMEGA328

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | JP2.6, U2.28 (PC5(ADC5/SCL)) |
| 1 | SDA | JP2.5, U2.27 (PC4(ADC4/SDA)) |

## JP9 · A6 analog access

A6 reaches the corresponding AVR analog channel.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A6 | U2.19 (ADC6) |
| 1 | GND | C1.1, C4.1, C10.2, C13.C (-), C19.C (-), JP1.GND (6), JP2.9, JP10.1, JP11.2, JP12.1, LED1.C, Q9.2 (E) and 9 more in the pin evidence |

## JP8 · Control and status

Use the control or status pins · Exposes RST · connects to C3 0.1uF / R1 10k

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RST | C3.2, R1.1, U2.29 (PC6(/RESET)) |
