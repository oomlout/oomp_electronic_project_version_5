# Adafruit Qualia Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## ISP1 · AVR programming

MISO, MOSI, SCLK and RST reach IC1. D2 connects VCC to the ISP supply contact.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C12.2, C13.2 and 46 more in the pin evidence |
| 1 | MISO | IC1.6 ((MISO/DO/AIN1/OC0B/OC1A/PCINT1)PB1), R14.1 |
| 4 | MOSI | IC1.5 ((MOSI/DI/SDA/AIN0/OC0A/OC1A/AREF/PCINT0)PB0), SW3.B (S) |
| 2 | Net-(ISP1-VCC) | D2.C |
| 5 | RST | IC1.1 ((RESET/DW/ADC0/PCINT5)PB5) |
| 3 | SCLK | IC1.7 ((SCK/USCK/SCL/ADC1/T0/INT0/PCINT2)PB2) |

## JP1 · Brightness control

PWM reaches the panel backlight driver and R14 connects it to IC1 MISO.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWM | R14.2, U1.27 (PWM) |
