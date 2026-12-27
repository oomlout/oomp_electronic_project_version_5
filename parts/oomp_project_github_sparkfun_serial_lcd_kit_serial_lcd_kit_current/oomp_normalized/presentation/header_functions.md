# Serial LCD Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control and status

Use the control or status pins · Exposes RESET · connects to C5 0.1uF / IC1 ATmega328-DIP-Prgrammed

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RESET | C5.1, IC1.1 (PC6(/RESET)), J1.5, R1.P$1 (1) |

## JP7 · Analog channels A0 to A5

Access the six ATmega328 analog inputs.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | IC1.23 (PC0(ADC0)) |
| 2 | A1 | IC1.24 (PC1(ADC1)) |
| 3 | A2 | IC1.25 (PC2(ADC2)) |
| 4 | A3 | IC1.26 (PC3(ADC3)) |
| 5 | A4 | IC1.27 (PC4(ADC4/SDA)) |
| 6 | A5 | IC1.28 (PC5(ADC5/SCL)) |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes 5V, D10, D11, D12, D13, GND, RX and more · connects to IC1 ATmega328-DIP-Prgrammed / J1 AVR_SPI_PRG_6PTH

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C3.1 (+), C4.1, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), J1.2, JP1.1, JP4.4, JP6.3, Q1.3 (C), R1.P$2 (2), R4.3 (CW) and 1 more in the pin evidence |
| 5 | D10 | IC1.16 (PB2(SS/OC1B)) |
| 6 | D11 | IC1.17 (PB3(MOSI/OC2)), J1.4 |
| 7 | D12 | IC1.18 (PB4(MISO)), J1.1 |
| 8 | D13 | IC1.19 (PB5(SCK)), J1.3 |
| 2 | GND | C1.2, C2.2, C3.2 (-), C4.2, IC1.22 (AGND), IC1.8 (GND), J1.6, JP1.2, JP4.5, JP4.6, JP6.2, R4.1 (CCW) and 6 more in the pin evidence |
| 3 | RX | IC1.2 (PD0(RXD)), JP1.3, JP4.3, JP6.1 |
| 4 | TX | IC1.3 (PD1(TXD)), JP4.2 |

## JP6 · Serial display input

Connect a serial source to RX with 5V and ground. There is no TX contact on this header.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C3.1 (+), C4.1, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), J1.2, JP1.1, JP4.4, JP5.1, Q1.3 (C), R1.P$2 (2), R4.3 (CW) and 1 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2 (-), C4.2, IC1.22 (AGND), IC1.8 (GND), J1.6, JP1.2, JP4.5, JP4.6, JP5.2, R4.1 (CCW) and 6 more in the pin evidence |
| 1 | RX | IC1.2 (PD0(RXD)), JP1.3, JP4.3, JP5.3 |

## JP4 · UART serial

Connect serial transmit and receive lines · Exposes 5V, DTR, GND, RX, TX · connects to IC1 ATmega328-DIP-Prgrammed / C5 0.1uF

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C3.1 (+), C4.1, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), J1.2, JP1.1, JP5.1, JP6.3, Q1.3 (C), R1.P$2 (2), R4.3 (CW) and 1 more in the pin evidence |
| 1 | DTR | C5.2 |
| 5 | GND | C1.2, C2.2, C3.2 (-), C4.2, IC1.22 (AGND), IC1.8 (GND), J1.6, JP1.2, JP5.2, JP6.2, R4.1 (CCW), U1.1 (VSS) and 5 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2 (-), C4.2, IC1.22 (AGND), IC1.8 (GND), J1.6, JP1.2, JP5.2, JP6.2, R4.1 (CCW), U1.1 (VSS) and 5 more in the pin evidence |
| 3 | RX | IC1.2 (PD0(RXD)), JP1.3, JP5.3, JP6.1 |
| 2 | TX | IC1.3 (PD1(TXD)), JP5.4 |
