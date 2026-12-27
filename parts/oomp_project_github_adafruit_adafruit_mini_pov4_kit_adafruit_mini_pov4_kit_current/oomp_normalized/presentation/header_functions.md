# Adafruit Mini POV4 Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access + UART serial

Exposes 3.3V, GND, RESET, RXD, SCL, SDA, SENSOR and more · connects to IC1 ATmega8/88/168/168P/328P / ISP0 AVR-ISP-6

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, C3.+, IC1.20 (AVCC), IC1.7 (VCC), ISP0.2 (VTG), JP1.1, TM2.1 (A) |
| 7 | GND | C1.2, C2.-, C3.-, D3.A, D4.A, IC1.22 (AGND), IC1.8 (GND), ISP0.6 (GND), JP1.2, Q1.G (GND), Q2.1 (E), Q3.1 (E) and 5 more in the pin evidence |
| 1 | RESET | IC1.1 (PC6(/RESET)), ISP0.5 (RST) |
| 2 | RXD | IC1.2 (PD0(RXD)) |
| 5 | SCL | IC1.28 (PC5(ADC5/SCL)) |
| 4 | SDA | IC1.27 (PC4(ADC4/SDA)) |
| 6 | SENSOR | IC1.16 (PB2(SS/OC1B)) |
| 3 | TXD | IC1.3 (PD1(TXD)) |

## JP1 · Power rails

Exposes 3.3V, GND

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C3.+, IC1.20 (AVCC), IC1.7 (VCC), ISP0.2 (VTG), JP2.8, TM2.1 (A) |
| 2 | GND | C1.2, C2.-, C3.-, D3.A, D4.A, IC1.22 (AGND), IC1.8 (GND), ISP0.6 (GND), JP2.7, Q1.G (GND), Q2.1 (E), Q3.1 (E) and 5 more in the pin evidence |
