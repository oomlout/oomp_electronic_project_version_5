# Serial 7 Segment Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to ATMEGA328P-AU0 ATMEGA328P-AU

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | ATMEGA328P-AU0.28 (PC5(ADC5/SCL)), JP7.2 |
| 1 | SDA | ATMEGA328P-AU0.27 (PC4(ADC4/SDA)), JP7.1 |

## JP6 · Power rails

Exposes GND, VCC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, JP8.2, JP11.1, JP12.3 |
| 1 | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, JP8.1, JP11.2, JP12.4, R1.2 |

## JP7 · I²C access

Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to ATMEGA328P-AU0 ATMEGA328P-AU

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | ATMEGA328P-AU0.28 (PC5(ADC5/SCL)), JP2.2 |
| 1 | SDA | ATMEGA328P-AU0.27 (PC4(ADC4/SDA)), JP2.1 |

## JP8 · Power rails

Exposes GND, VCC

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, JP6.2, JP11.1, JP12.3 |
| 1 | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, JP6.1, JP11.2, JP12.4, R1.2 |

## JP12 · SPI access

Access the synchronous serial bus · Exposes ADC6, ADC7, GND, MISO, MOSI, RESET, RX and more · connects to ATMEGA328P-AU0 ATMEGA328P-AU / C3 0.1uF

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ADC6 | ATMEGA328P-AU0.19 (ADC6) |
| 1 | ADC7 | ATMEGA328P-AU0.22 (ADC7) |
| 3 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, JP6.2, JP8.2, JP11.1 |
| 5 | MISO | ATMEGA328P-AU0.16 (PB4(MISO)) |
| 8 | MOSI | ATMEGA328P-AU0.15 (PB3(MOSI/OC2)) |
| 7 | RESET | ATMEGA328P-AU0.29 (PC6(/RESET)), C3.1, R1.1 |
| 10 | RX | ATMEGA328P-AU0.30 (PD0(RXD)), JP11.3 |
| 6 | SCK | ATMEGA328P-AU0.17 (PB5(SCK)) |
| 4 | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, JP6.1, JP8.1, JP11.2, R1.2 |
| 9 | ~{SS} | ATMEGA328P-AU0.14 (PB2(SS/OC1B)) |

## JP11 · UART serial

Connect serial transmit and receive lines · Exposes GND, RX, TX, VCC · connects to ATMEGA328P-AU0 ATMEGA328P-AU / C3 0.1uF

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | ATMEGA328P-AU0.21 (GND), ATMEGA328P-AU0.3 (GND), ATMEGA328P-AU0.5 (AGND), C1.2, C4.1, JP6.2, JP8.2, JP12.3 |
| 5 | Net-(C3-Pad2) | C3.2 |
| 3 | RX | ATMEGA328P-AU0.30 (PD0(RXD)), JP12.10 |
| 4 | TX | ATMEGA328P-AU0.31 (PD1(TXD)) |
| 2 | VCC | ATMEGA328P-AU0.18 (AVCC), ATMEGA328P-AU0.4 (VCC), ATMEGA328P-AU0.6 (VCC), C1.1, JP6.1, JP8.1, JP12.4, R1.2 |
