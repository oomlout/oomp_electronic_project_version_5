# Adafruit USB Power Gauge · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Gauge signal

Access the ATtiny85 OUT line on a single contact.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT | IC3.2 ((XTAL1/CLKI/OC1B/ADC3/PCINT3)PB3), R2.1, U2.1 (OUT) |

## JP2 · SPI access

Access the synchronous serial bus · Exposes GND, MOSI, RST, SCK, TX, VIN- · connects to IC3 ATTINY85V-10S / C8 10uF

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C8.2, IC3.4 (GND), R2.2, U2.2 (GND), X2.GND, X3.GND |
| 3 | MOSI | IC3.5 ((MOSI/DI/SDA/AIN0/OC0A/OC1A/AREF/PCINT0)PB0), R6.1 |
| 2 | RST | IC3.1 ((RESET/DW/ADC0/PCINT5)PB5) |
| 4 | SCK | IC3.7 ((SCK/USCK/SCL/ADC1/T0/INT0/PCINT2)PB2), R3.1 |
| 5 | TX | IC3.6 ((MISO/DO/AIN1/OC0B/OC1A/PCINT1)PB1) |
| 1 | VIN- | C8.1, IC3.8 (VCC), RSHUNT0.1, U2.4 (VIN-), X3.VBUS |
