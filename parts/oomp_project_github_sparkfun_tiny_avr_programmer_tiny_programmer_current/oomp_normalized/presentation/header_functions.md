# Tiny Programmer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Check reversed X1 symbol functions against USB-A-H physical pad orientation before reuse.

## JP1 · Control and status

Use the control or status pins · Exposes 2, 3, GND, RST · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2 | JP3.2 |
| 3 | 3 | JP3.3 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, D1.2 (A), D2.2 (A), JP3.4, JP9.6, JP12.6, LED1.C, U1.14 (GND), X1.GND (VBUS) |
| 1 | RST | JP3.1, JP9.5, JP12.1, SJ1.2, U1.10 ((PCINT3/T0/ADC3)PA3) |

## JP2 · SPI access

Access the synchronous serial bus · Exposes MISO, MOSI, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | MISO | JP4.2, JP9.1, JP12.3, U1.8 ((PCINT5/OC1B/MISO/DO/ADC5)PA5) |
| 1 | MOSI | JP4.1, JP9.4, JP12.2, R5.2, U1.7 ((PCINT6/OC1A/SDA/MOSI/ADC6)PA6) |
| 3 | SCK | JP4.3, JP9.3, JP12.5, U1.9 ((PCINT4/T1/SCL/USCK/ADC4)PA4) |
| 4 | VCC | C1.1, C3.1, JP4.4, JP12.4, R3.2, R4.2, SJ2.1, U1.1 (VCC), X1.VBUS (GND) |

## JP3 · Control and status

Use the control or status pins · Exposes 2, 3, GND, RST · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 2 | JP1.2 |
| 3 | 3 | JP1.3 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, D1.2 (A), D2.2 (A), JP1.4, JP9.6, JP12.6, LED1.C, U1.14 (GND), X1.GND (VBUS) |
| 1 | RST | JP1.1, JP9.5, JP12.1, SJ1.2, U1.10 ((PCINT3/T0/ADC3)PA3) |

## JP4 · SPI access

Access the synchronous serial bus · Exposes MISO, MOSI, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | MISO | JP2.2, JP9.1, JP12.3, U1.8 ((PCINT5/OC1B/MISO/DO/ADC5)PA5) |
| 1 | MOSI | JP2.1, JP9.4, JP12.2, R5.2, U1.7 ((PCINT6/OC1A/SDA/MOSI/ADC6)PA6) |
| 3 | SCK | JP2.3, JP9.3, JP12.5, U1.9 ((PCINT4/T1/SCL/USCK/ADC4)PA4) |
| 4 | VCC | C1.1, C3.1, JP2.4, JP12.4, R3.2, R4.2, SJ2.1, U1.1 (VCC), X1.VBUS (GND) |

## JP12 · SPI access

Access the synchronous serial bus · Exposes GND, MISO, MOSI, RST, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / U1 ATTINY84

[Highlight B13](functional_blocks.html#B13) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.2, C4.2, D1.2 (A), D2.2 (A), JP1.4, JP3.4, JP9.6, LED1.C, U1.14 (GND), X1.GND (VBUS) |
| 3 | MISO | JP2.2, JP4.2, JP9.1, U1.8 ((PCINT5/OC1B/MISO/DO/ADC5)PA5) |
| 2 | MOSI | JP2.1, JP4.1, JP9.4, R5.2, U1.7 ((PCINT6/OC1A/SDA/MOSI/ADC6)PA6) |
| 1 | RST | JP1.1, JP3.1, JP9.5, SJ1.2, U1.10 ((PCINT3/T0/ADC3)PA3) |
| 5 | SCK | JP2.3, JP4.3, JP9.3, U1.9 ((PCINT4/T1/SCL/USCK/ADC4)PA4) |
| 4 | VCC | C1.1, C3.1, JP2.4, JP4.4, R3.2, R4.2, SJ2.1, U1.1 (VCC), X1.VBUS (GND) |
