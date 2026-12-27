# SPIShortcut · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, RESET, SCL, SDA, VUSB · connects to IC2 ATMEGA168 / R1 10k

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C2.1, C4.A (+), IC2.18 (AVCC), IC2.4 (VCC), IC2.6 (VCC), JP3.6, R1.2, UNK3.3V0.5 (OUT) |
| 6 | GND | C1.2, C2.2, C3.2, C4.C (-), IC1.18 (GND2), IC1.21 (GND3), IC1.25 (AGND), IC1.26 (TEST), IC1.7 (GND1), IC2.21 (GND), IC2.3 (GND), IC2.5 (AGND) and 5 more in the pin evidence |
| 1 | RESET | IC2.29 (PC6(/RESET)), R1.1, S1.2 |
| 4 | SCL | IC2.28 (PC5(ADC5/SCL)) |
| 3 | SDA | IC2.27 (PC4(ADC4/SDA)) |
| 2 | VUSB | C3.1, IC1.20 (VCC), UNK3.3V0.1 (IN), UNK3.3V0.3 (EN), X1.VBUS |

## JP3 · SPI access

Access the synchronous serial bus · Exposes 3.3V, CS, GND, MISO, MOSI, SCK · connects to IC2 ATMEGA168

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C2.1, C4.A (+), IC2.18 (AVCC), IC2.4 (VCC), IC2.6 (VCC), JP1.5, R1.2, UNK3.3V0.5 (OUT) |
| 2 | CS | IC2.14 (PB2(SS/OC1B)) |
| 1 | GND | C1.2, C2.2, C3.2, C4.C (-), IC1.18 (GND2), IC1.21 (GND3), IC1.25 (AGND), IC1.26 (TEST), IC1.7 (GND1), IC2.21 (GND), IC2.3 (GND), IC2.5 (AGND) and 5 more in the pin evidence |
| 4 | MISO | IC2.16 (PB4(MISO)) |
| 5 | MOSI | IC2.15 (PB3(MOSI/OC2)) |
| 3 | SCK | IC2.17 (PB5(SCK)) |
